import asyncio
import logging
import random
from compression import zstd
from typing import TYPE_CHECKING, Any, Final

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
