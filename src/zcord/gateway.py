from __future__ import annotations

import asyncio
import inspect
import logging
import random
import urllib.parse
import zlib
from typing import TYPE_CHECKING, Any, Final

import aiohttp
import orjson

from zcord.api.codes.enums import GatewayCloseEventCode, GatewayOpCode
from zcord.api.gateway.models import (
    Identify,
    IdentifyConnectionProperties,
    Resume,
)
from zcord.http.rest.gateway import get_gateway_bot
from zcord.missing import MISSING

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable
    from contextlib import AbstractAsyncContextManager

    from zcord.api.gateway.models import (
        GatewayPresenceUpdate,
        GetGatewayBotResponse,
    )
    from zcord.bitfields import Intents
    from zcord.http.client import HTTPClient

log = logging.getLogger(__name__)

type Dispatch = Callable[[str, dict[str, Any]], Awaitable[None] | Any]


class ZlibStream:
    """Decompress zlib-stream gateway messages."""

    SUFFIX: Final = b"\x00\x00\xff\xff"

    _buffer: bytearray
    _inflator: zlib._Decompress

    def __init__(self) -> None:
        self.reset()

    @property
    def end_index(self) -> int | None:
        index = self._buffer.find(self.SUFFIX)
        if index < 0:
            return None
        return index + len(self.SUFFIX)

    def feed(self, chunk: bytes) -> list[bytes]:
        """Feed the `chunk` to the inflator.


        Returns:
            Complete decompressed messages.
        """
        self._buffer.extend(chunk)
        messages: list[bytes] = []
        while (end := self.end_index) is not None:
            message = bytes(self._buffer[:end])
            del self._buffer[:end]
            messages.append(self._inflator.decompress(message))
        return messages

    def reset(self) -> None:
        self._buffer = bytearray()
        self._inflator = zlib.decompressobj()


class Backoff:
    """Reconnect delay and failure tracking."""

    DELAY_STEP: Final = 1.0
    DELAY_CAP: Final = 60.0
    MAX_CONNECT_FAILURES: Final = 5

    def __init__(self, *, rng: Callable[[], float] = random.random) -> None:
        self._rng = rng

        self._delay = 0.0
        self._connect_failures = 0

    @property
    def reconnect_delay(self) -> float:
        return self._delay + self._rng()

    @property
    def connect_failures(self) -> int:
        return self._connect_failures

    def record_connect_failure(self) -> bool:
        """Record a failed connect.

        Returns:
            Whether this failure has reached the `MAX_CONNECT_FAILURES`.
        """
        self._connect_failures += 1
        return self._connect_failures >= self.MAX_CONNECT_FAILURES

    def record_connect_success(self) -> None:
        self._connect_failures = 0

    def increase_delay(self) -> None:
        self._delay = min(self._delay + self.DELAY_STEP, self.DELAY_CAP)

    def reset_delay(self) -> None:
        self._delay = 0


class Heartbeat:
    """Send gateway heartbeats and watch for ACKs."""

    def __init__(
        self,
        *,
        send: Callable[[], Awaitable[None]],
        on_timeout: Callable[[], Awaitable[None]],
        rng: Callable[[], float] = random.random,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
        timeout: Callable[
            [float], AbstractAsyncContextManager[Any]
        ] = asyncio.timeout,
    ) -> None:
        self._send = send
        self._on_timeout = on_timeout
        self._rng = rng
        self._sleep = sleep
        self._timeout = timeout

        self._interval = 0.0
        self._task: asyncio.Task[None] | None = None
        self._ack = asyncio.Event()

    async def start(self, interval: float) -> None:
        await self.stop()
        self._interval = interval
        self._task = asyncio.create_task(self._run())

    async def stop(self) -> None:
        if self._task is None:
            return
        self._task.cancel()
        await asyncio.gather(self._task, return_exceptions=True)
        self._task = None

    def ack(self) -> None:
        self._ack.set()

    async def _run(self) -> None:
        await self._sleep(self._interval * self._rng())
        await self._send()
        while True:
            try:
                await self._wait_for_ack()
            except TimeoutError:
                log.warning("heartbeat timed out")
                await self._on_timeout()
                return
            await self._sleep(self._interval)
            await self._send()

    async def _wait_for_ack(self) -> None:
        async with self._timeout(self._interval):
            await self._ack.wait()
        self._ack.clear()


class Gateway:
    """Gateway transport."""

    VERSION: Final = 10
    ENCODING: Final = "json"
    COMPRESSION: Final = "zlib-stream"
    DEFAULT_WS_URL: Final = "wss://gateway.discord.gg/"

    LARGE_THRESHOLD_MIN: Final = 50
    LARGE_THRESHOLD_MAX: Final = 250

    def __init__(
        self,
        *,
        http: HTTPClient,
        token: str,
        intents: Intents,
        presence: GatewayPresenceUpdate | MISSING = MISSING,
        large_threshold: int | MISSING = MISSING,
        dispatch: Dispatch | None = None,
        ws_connect: Callable[[str], AbstractAsyncContextManager[Any]]
        | None = None,
        backoff: Backoff | None = None,
    ) -> None:
        if large_threshold is not MISSING and large_threshold not in range(
            self.LARGE_THRESHOLD_MIN, self.LARGE_THRESHOLD_MAX + 1
        ):
            raise ValueError("large_threshold must be between 50 and 250.")

        self._http = http
        self._token = token
        self._intents = intents
        self._presence = presence
        self._large_threshold = large_threshold
        self._dispatch = dispatch
        self._ws_connect = ws_connect
        self._backoff = backoff or Backoff()

        self._session: aiohttp.ClientWebSocketResponse | None = None
        self._gateway_response: GetGatewayBotResponse | None = None
        self._sequence: int | None = None
        self._resume_url: str | None = None
        self._session_id: str | None = None
        self._reconnect_event = asyncio.Event()

        self._stream = ZlibStream()
        self._heartbeat = Heartbeat(
            send=self._send_heartbeat,
            on_timeout=self._on_heartbeat_timeout,
        )
        self._closed = False

    @property
    def _identify_payload(self) -> dict[str, Any]:
        identify = Identify(
            token=self._token,
            properties=IdentifyConnectionProperties(),
            intents=self._intents,
            large_threshold=self._large_threshold,
            presence=self._presence,
        )
        return {
            "op": GatewayOpCode.IDENTIFY,
            "d": identify._to_payload(),
        }

    @property
    def _resume_payload(self) -> dict[str, Any]:
        if self._session_id is None:
            raise RuntimeError("gateway resume error: unknown session_id")
        if self._sequence is None:
            raise RuntimeError("gateway resume error: unknown sequence")

        resume = Resume(
            token=self._token,
            session_id=self._session_id,
            seq=self._sequence,
        )
        return {
            "op": GatewayOpCode.RESUME,
            "d": resume._to_payload(),
        }

    @property
    def _heartbeat_payload(self) -> dict[str, Any]:
        return {"op": GatewayOpCode.HEARTBEAT, "d": self._sequence}

    @property
    def ws_url(self) -> str:
        if self._resume_url is not None:
            url = self._resume_url
        elif self._gateway_response is not None:
            url = self._gateway_response.url
        else:
            url = self.DEFAULT_WS_URL
        params = {
            "v": self.VERSION,
            "encoding": self.ENCODING,
            "compress": self.COMPRESSION,
        }
        return f"{url}?{urllib.parse.urlencode(params)}"

    @property
    def _needs_gateway_bot(self) -> bool:
        return (
            self._ws_connect is None
            and self._gateway_response is None
            and self._resume_url is None
        )

    async def _handle_connection(
        self, ws: aiohttp.ClientWebSocketResponse
    ) -> None:
        async for msg in ws:
            if msg.type in (
                aiohttp.WSMsgType.CLOSED,
                aiohttp.WSMsgType.CLOSING,
            ):
                break
            if msg.type is aiohttp.WSMsgType.BINARY:
                for message in self._stream.feed(msg.data):
                    await self._handle_ws_msg(message)
            elif msg.type is aiohttp.WSMsgType.TEXT:
                await self._handle_ws_msg(msg.data)
        await self._handle_ws_close_msg(ws.close_code)

    async def _handle_ws_close_msg(self, close_code: int | None) -> None:
        if close_code is None:
            return
        log.debug("websocket was closed with code: %d", close_code)

        match close_code:
            case GatewayCloseEventCode.DISALLOWED_INTENTS:
                await self.close()
                log.error(
                    "You have enabled some privileged intents "
                    "that are not enabled in the Developer Portal."
                )
            case GatewayCloseEventCode.AUTHENTICATION_FAILED:
                await self.close()
                log.error("authentication failed, check your bot token.")

    def _update_sequence(self, seq: int | None) -> None:
        if seq is not None:
            self._sequence = seq

    async def _handle_ws_msg(self, data: str | bytes) -> None:
        payload = orjson.loads(data)
        op = int(payload["op"])
        event_data = payload.get("d")
        self._update_sequence(payload.get("s"))

        match op:
            case GatewayOpCode.HELLO:
                await self._on_hello(event_data)
            case GatewayOpCode.HEARTBEAT_ACK:
                log.debug("HEARTBEAT_ACK received")
                self._heartbeat.ack()
            case GatewayOpCode.HEARTBEAT:
                await self._send_heartbeat()
            case GatewayOpCode.DISPATCH:
                await self._on_dispatch(payload.get("t"), event_data)
            case GatewayOpCode.RECONNECT:
                log.info("resuming connection...")
                await self._disconnect()
            case GatewayOpCode.INVALID_SESSION:
                log.info("INVALID_SESSION received, reconnecting...")
                if not event_data:
                    self._reset_session()
                await self._disconnect()
            case _:
                log.debug("unhandled opcode: %s", op)

    async def _on_hello(self, data: dict[str, Any]) -> None:
        interval = data["heartbeat_interval"] / 1000
        log.debug("HELLO received, heartbeat_interval: %s", interval)
        await self._heartbeat.start(interval)
        if self._session_id is not None:
            await self._send_resume()
            return
        await self._send_identify()

    def _reset_session(self) -> None:
        self._session_id = None
        self._resume_url = None
        self._sequence = None
        self._gateway_response = None

    async def _send_resume(self) -> None:
        log.debug("sending RESUME...")
        await self._send(self._resume_payload)

    async def _send_identify(self) -> None:
        log.debug("sending IDENTIFY...")
        await self._send(self._identify_payload)

    async def _send_heartbeat(self) -> None:
        log.debug("sending HEARTBEAT...")
        await self._send(self._heartbeat_payload)

    async def _on_dispatch(self, name: str | None, data: Any) -> None:
        if name is None:
            return
        log.debug("DISPATCH: %s", name)
        if name == "READY" and isinstance(data, dict):
            self._on_ready(data)
        if self._dispatch is not None:
            result = self._dispatch(name, data)
            if inspect.isawaitable(result):
                await result

    def _on_ready(self, data: dict[str, Any]) -> None:
        self._backoff.reset_delay()
        self._resume_url = data["resume_gateway_url"]
        self._session_id = data["session_id"]
        log.info(
            "session ID: %s has connected to the gateway", self._session_id
        )

    async def _send(self, payload: dict[str, Any]) -> None:
        if self._session is not None and not self._session.closed:
            await self._session.send_bytes(orjson.dumps(payload))
            return
        log.debug(
            "session closed while trying to send payload %s", payload["op"]
        )

    async def _get_gateway_bot(self) -> None:
        if self._gateway_response is None:
            self._gateway_response = await get_gateway_bot(self._http)

    async def connect(self) -> None:
        if self._needs_gateway_bot:
            await self._get_gateway_bot()

        log.debug("websocket URL: %s", self.ws_url)
        self._stream.reset()
        ws_connect = self._ws_connect or self._http.session.ws_connect

        try:
            async with ws_connect(self.ws_url) as ws:
                self._backoff.record_connect_success()
                self._session = ws
                await self._handle_connection(ws)
        except (aiohttp.ClientError, OSError) as exc:
            if self._backoff.record_connect_failure():
                log.error(
                    "failed to connect to gateway %d times in a row: %s",
                    self._backoff.connect_failures,
                    exc,
                )
                raise
            log.warning(
                "failed to connect to gateway (%d/%d): %s",
                self._backoff.connect_failures,
                Backoff.MAX_CONNECT_FAILURES,
                exc,
            )
        finally:
            self._session = None

    async def try_reconnect(self) -> None:
        if self._closed:
            return
        delay = self._backoff.reconnect_delay
        log.info("reconnecting in %.2f seconds...", delay)
        self._reconnect_event.clear()
        try:
            async with asyncio.timeout(delay):
                await self._reconnect_event.wait()
        except TimeoutError:
            self._backoff.increase_delay()

    async def run(self) -> None:
        """Initialize connection loop."""
        while not self._closed:
            await self.connect()
            await self.try_reconnect()

    async def _on_heartbeat_timeout(self) -> None:
        await self._close_session(message=b"heartbeat timeout")

    async def _close_session(
        self,
        *,
        code: aiohttp.WSCloseCode = aiohttp.WSCloseCode.GOING_AWAY,
        message: bytes = b"",
    ) -> None:
        if self._session is not None and not self._session.closed:
            log.debug("closing gateway session (code=%s)", code)
            await self._session.close(code=code, message=message)

    async def _disconnect(
        self,
        *,
        code: aiohttp.WSCloseCode = aiohttp.WSCloseCode.GOING_AWAY,
        message: bytes = b"",
    ) -> None:
        log.debug("gateway disconnected (code=%s)", code)
        await self._heartbeat.stop()
        await self._close_session(code=code, message=message)

    async def close(self) -> None:
        await self._disconnect(code=aiohttp.WSCloseCode.OK)
        self._closed = True
        self._reconnect_event.set()
