import asyncio
import time
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    from collections.abc import AsyncGenerator, Awaitable, Callable

_MAJOR_RESOURCES = ("channels", "guilds", "webhooks")


def route_key(method: str, path: str) -> str:
    """Build a route identity used for bucket grouping."""
    major = False
    key: list[str] = []
    for part in path.split("?", 1)[0].split("/"):
        if part.isdigit() and not major:
            key.append("*")
        else:
            key.append(part)
        major = part in _MAJOR_RESOURCES
    return f"{method} {'/'.join(key)}"


def major_key(path: str) -> str:
    """Return the top-level resource segment this route counts against."""
    parts = path.split("?", 1)[0].split("/")
    majors = [
        f"{part}/{parts[i + 1]}"
        for i, part in enumerate(parts)
        if part in _MAJOR_RESOURCES and i + 1 < len(parts)
    ]
    return " ".join(majors)


class RateLimiter:
    """Hold the global gate and one [`Bucket`][] per rate limit bucket."""

    GLOBAL_LIMIT: Final = 50
    """Max reqs/sec/bot."""

    GLOBAL_WINDOW: Final = 1.0

    def __init__(
        self,
        *,
        clock: Callable[[], float] = time.monotonic,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    ) -> None:
        self._clock = clock
        self._sleep = sleep

        self._buckets: dict[str, Bucket] = {}
        self._hashes: dict[str, str] = {}
        self._global_remaining = self.GLOBAL_LIMIT
        self._global_reset_at = 0.0
        self._global_hold_until = 0.0

    @asynccontextmanager
    async def slot(
        self, method: str, path: str, *, global_limited: bool = True
    ) -> AsyncGenerator[Bucket]:
        """Hold a request slot until the global and route limits allow it."""
        if global_limited:
            await self._global_acquire()
        bucket = self._bucket(method, path)
        async with bucket.slot():
            yield bucket

    def learn(self, method: str, path: str, bucket_hash: str | None) -> None:
        """Group routes under a shared `X-RateLimit-Bucket` hash."""
        route = route_key(method, path)
        if not bucket_hash or self._hashes.get(route) == bucket_hash:
            return

        old_key = self._bucket_key(method, path)
        self._hashes[route] = bucket_hash
        new_key = self._bucket_key(method, path)
        if old_key == new_key:
            return

        moved = self._buckets.pop(old_key, None)
        dest = self._buckets.get(new_key)

        if moved is None:
            self._buckets.setdefault(new_key, self._make_bucket())
        elif dest is None:
            self._buckets[new_key] = moved
        else:
            dest.merge_from(moved)

    def hold_global(self, retry_after: float) -> None:
        """Pause all globally limited requests."""
        now = self._clock()
        self._global_hold_until = max(
            self._global_hold_until, now + retry_after
        )

    async def _global_acquire(self) -> None:
        while True:
            now = self._clock()
            if now >= self._global_reset_at:
                self._global_remaining = self.GLOBAL_LIMIT
                self._global_reset_at = now + self.GLOBAL_WINDOW
            if self._global_hold_until > now:
                await self._sleep(self._global_hold_until - now)
                continue
            if self._global_remaining > 0:
                self._global_remaining -= 1
                return
            await self._sleep(self._global_reset_at - now)

    def _bucket(self, method: str, path: str) -> Bucket:
        key = self._bucket_key(method, path)
        if (bucket := self._buckets.get(key)) is None:
            bucket = self._make_bucket()
            self._buckets[key] = bucket
        return bucket

    def _bucket_key(self, method: str, path: str) -> str:
        route = route_key(method, path)
        ident = self._hashes.get(route, route)
        return f"{ident} {major_key(path).strip()}"

    def _make_bucket(self) -> Bucket:
        return Bucket(clock=self._clock, sleep=self._sleep)


class Bucket:
    """Rate limit state for one Discord bucket."""

    def __init__(
        self,
        *,
        clock: Callable[[], float] = time.monotonic,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    ) -> None:
        self._clock = clock
        self._sleep = sleep

        self._lock = asyncio.Lock()
        self._remaining = 1
        self._reset_at = 0.0
        self._hold_until = 0.0

    @asynccontextmanager
    async def slot(self) -> AsyncGenerator[None]:
        """Hold one request slot.

        The lock is held for the whole request, so only one in-flight
        request uses this bucket at a time."""
        async with self._lock:
            await self._wait_ready()
            yield

    async def _wait_ready(self) -> None:
        while True:
            now = self._clock()
            blocked_until = self._hold_until
            if self._remaining <= 0:
                blocked_until = max(blocked_until, self._reset_at)
            if blocked_until <= now:
                return
            await self._sleep(blocked_until - now)

    def update(
        self, *, remaining: int | None, reset_after: float | None
    ) -> None:
        """Sync state from Discord ratelimit headers."""
        self._remaining = remaining or self._remaining
        self._reset_at = (
            self._clock() + reset_after
            if reset_after is not None
            else self._reset_at
        )

    def hold(self, retry_after: float) -> None:
        """Block this bucket until `retry_after` elapses."""
        self._hold_until = max(self._hold_until, self._clock() + retry_after)

    def merge_from(self, other: Bucket) -> None:
        """Merge state from another bucket conservatively."""
        self._remaining = min(self._remaining, other._remaining)
        self._reset_at = max(self._reset_at, other._reset_at)
        self._hold_until = max(self._hold_until, other._hold_until)
