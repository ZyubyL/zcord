import asyncio
import logging
import random
import sys
from compression import zstd
from typing import TYPE_CHECKING, Any, Final

import aiohttp
import orjson

from zcord.enums.gateway import GatewayOpcode
from zcord.errors import GatewayReconnectError

if TYPE_CHECKING:
    from collections.abc import Awaitable, Callable
    from contextlib import AbstractAsyncContextManager

log = logging.getLogger(__name__)


class ZstdStream:
    """zstd-stream handler for the Discord gateway."""

    def __init__(self) -> None:
        self._buffer = bytearray()

    def feed(self, chunk: bytes) -> list[bytes]:
        self._buffer.extend(chunk)
        payloads: list[bytes] = []
        while self._buffer:
            decompressor = zstd.ZstdDecompressor()
            out = decompressor.decompress(bytes(self._buffer), max_length=-1)
            if not decompressor.eof:
                return payloads
            if out:
                payloads.append(out)
            self._buffer = bytearray(decompressor.unused_data)
        return payloads

    def reset(self) -> None:
        self._buffer.clear()


class Backoff:
    """Reconnect backoff logic."""

    DELAY_STEP: Final = 1.0
    DELAY_CAP: Final = 60.0
    MAX_CONNECT_FAILURES: Final = 5
    """After this many times it will just disconnect."""

    def __init__(self, *, rng: Callable[[], float] = random.random) -> None:
        """
        Args:
            rng:
                Source of the random jitter added to the connection delay.
        """
        self._rng = rng

        self._delay = 0.0
        self._connect_failures = 0

    @property
    def reconnect_delay(self) -> float:
        """The delay before trying to reconnect (including jitter)."""
        return self._delay + self._rng()

    @property
    def connect_failures(self) -> int:
        """Number of consecutive connection failures."""
        return self._connect_failures

    def record_connect_failure(self) -> bool:
        """Register a failed connection attempt.

        Returns:
            Whether the failure streak has reached `MAX_CONNECT_FAILURES`.
        """
        self._connect_failures += 1
        return self._connect_failures >= self.MAX_CONNECT_FAILURES

    def record_connect_success(self) -> None:
        """If the gateway successfully connects. Clear the failure streak."""
        self._connect_failures = 0

    def increase_delay(self) -> None:
        """Increase the delay to reconnect, capped at `DELAY_CAP`."""
        self._delay = min(self._delay + self.DELAY_STEP, self.DELAY_CAP)

    def reset_delay(self) -> None:
        """Clear the reconnect delay when the websocket \
        has successfully connected."""
        self._delay = 0.0


class Heartbeat:
    """Keep a gateway connection alive."""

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
        """
        Args:
            send:
                Call to send one heartbeat payload.
            on_timeout:
                Call when the websocket missed an ACK deadline.
            rng:
                Source of the random jitter for the first `HEARTBEAT` payload.
            sleep:
                Call to sleep between heartbeats.
            timeout:
                Timeout context manager factory.
        """
        self._send = send
        self._on_timeout = on_timeout
        self._rng = rng
        self._sleep = sleep
        self._timeout = timeout

        self._interval = 0.0
        self._task: asyncio.Task[None] | None = None
        self._ack = asyncio.Event()

    async def start(self, interval: float) -> None:
        """Start the heartbeat task at `interval` seconds interval."""
        await self.stop()
        self._interval = interval
        self._ack.clear()
        self._task = asyncio.create_task(self._run())

    async def stop(self) -> None:
        """Cancel the heartbeat task and wait for it to finish."""
        if self._task is None:
            return
        self._task.cancel()
        await asyncio.gather(self._task, return_exceptions=True)
        self._task = None

    def ack(self) -> None:
        """Record a heartbeat ACK returned from the gateway."""
        self._ack.set()

    async def _run(self) -> None:
        await self._sleep(self._interval * self._rng())
        await self._send()
        while True:
            try:
                await self._wait_for_ack()
            except TimeoutError:
                log.warning("Heartbeat timed out")
                await self._on_timeout()
                return
            await self._sleep(self._interval)
            await self._send()

    async def _wait_for_ack(self) -> None:
        async with self._timeout(self._interval):
            await self._ack.wait()
        self._ack.clear()


class Gateway:
    """Discord gateway websocket transport."""

    DEFAULT_GATEWAY_URL: Final = "wss://gateway.discord.gg"
    VERSION: Final = 10
    ENCODING: Final = "json"
    COMPRESS: Final = "zstd-stream"

    def __init__(
        self,
        token: str,
        *,
        intents: int,
        session: aiohttp.ClientSession | None = None,
    ) -> None:
        self._token = token
        self._intents = intents
        self._session = session

        self._owns_session = session is None
        self._ws: aiohttp.ClientWebSocketResponse | None = None
        self._zstd = ZstdStream()
        self._heartbeat = Heartbeat(
            send=self.heartbeat, on_timeout=self._on_heartbeat_timeout
        )
        self._seq: int | None = None
        self._session_id: str | None = None
        self._resume_gateway_url: str | None = None

    @property
    def seq(self) -> int | None:
        return self._seq

    @property
    def close_code(self) -> int | None:
        return None if self._ws is None else self._ws.close_code

    def _ws_url(self, url: str | None = None) -> str:
        base = url or self._resume_gateway_url or self.DEFAULT_GATEWAY_URL
        if "?" in base:
            return base
        return (
            f"{base}/"
            f"?v={self.VERSION}"
            f"&encoding={self.ENCODING}"
            f"&compress={self.COMPRESS}"
        )

    def _http_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession()
            self._owns_session = True
        return self._session

    async def connect(self, url: str | None = None):
        await self._heartbeat.stop()
        if self._ws is not None and not self._ws.closed:
            await self._ws.close()
        self._ws = await self._http_session().ws_connect(
            self._ws_url(url), max_msg_size=0
        )
        self._zstd.reset()

    async def close(self, code: int = 1000) -> None:
        await self._heartbeat.stop()
        if self._ws is not None and not self._ws.closed:
            await self._ws.close(code=code)
        self._ws = None
        if self._owns_session and self._session and not self._session.closed:
            await self._session.close()
            self._session = None

    async def send(self, data: dict[str, Any]) -> None:
        if self._ws is None:
            raise RuntimeError("gateway is not connected")
        await self._ws.send_bytes(orjson.dumps(data))

    async def identify(self) -> None:
        await self.send(
            {
                "op": GatewayOpcode.IDENTIFY,
                "d": {
                    "token": self._token,
                    "intents": self._intents,
                    "properties": {
                        "os": sys.platform,
                        "browser": "zcord",
                        "device": "zcord",
                    },
                },
            }
        )

    async def resume(self) -> None:
        if self._session_id is None or self._seq is None:
            return await self.identify()
        await self.send(
            {
                "op": GatewayOpcode.RESUME,
                "d": {
                    "token": self._token,
                    "session_id": self._session_id,
                    "seq": self._seq,
                },
            }
        )

    async def heartbeat(self) -> None:
        await self.send({"op": GatewayOpcode.HEARTBEAT, "d": self._seq})

    async def _on_heartbeat_timeout(self) -> None:
        if self._ws is not None and not self._ws.closed:
            await self._ws.close(code=4000)

    async def receive(self) -> dict[str, Any] | None:
        """Read the next DISPATCH payload."""
        if self._ws is None:
            raise RuntimeError("gateway is not connected")

        async for msg in self._ws:
            match msg.type:
                case aiohttp.WSMsgType.BINARY:
                    payloads = self._zstd.feed(msg.data)
                case aiohttp.WSMsgType.TEXT:
                    payloads = [msg.data]
                case (
                    aiohttp.WSMsgType.CLOSE
                    | aiohttp.WSMsgType.CLOSED
                    | aiohttp.WSMsgType.ERROR
                ):
                    await self._heartbeat.stop()
                    return None
                case _:
                    continue

            for raw in payloads:
                payload = orjson.loads(raw)
                if (result := await self._handle(payload)) is not None:
                    return result

        await self._heartbeat.stop()
        return None

    async def _handle(self, payload: dict[str, Any]) -> dict[str, Any] | None:
        op = int(payload["op"])
        data = payload.get("d")
        if (seq := payload.get("s")) is not None:
            self._seq = seq

        match op:
            case GatewayOpcode.DISPATCH:
                if payload.get("t") == "READY" and isinstance(data, dict):
                    self._session_id = data["session_id"]
                    self._resume_gateway_url = data["resume_gateway_url"]
                return payload

            case GatewayOpcode.HELLO:
                if not isinstance(data, dict):
                    return None
                await self._heartbeat.start(data["heartbeat_interval"] / 1000)
                if self._session_id is not None and self._seq is not None:
                    await self.resume()
                else:
                    await self.identify()

            case GatewayOpcode.HEARTBEAT:
                await self.heartbeat()

            case GatewayOpcode.HEARTBEAT_ACK:
                self._heartbeat.ack()

            case GatewayOpcode.RECONNECT:
                await self._heartbeat.stop()
                raise GatewayReconnectError()

            case GatewayOpcode.INVALID_SESSION:
                resumable = data is True
                if not resumable:
                    self._session_id = None
                    self._seq = None
                    self._resume_gateway_url = None
                await self._heartbeat.stop()
                raise GatewayReconnectError(resumable=resumable)
