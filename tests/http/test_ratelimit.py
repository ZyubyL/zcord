from __future__ import annotations

import pytest

from zcord.http.ratelimit import Bucket, RateLimiter


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0
        self.slept: list[float] = []

    def __call__(self) -> float:
        return self.now

    async def sleep(self, delay: float) -> None:
        self.slept.append(delay)
        self.now += delay


def make_bucket() -> tuple[Bucket, FakeClock]:
    clock = FakeClock()
    return Bucket(clock=clock, sleep=clock.sleep), clock


def make_limiter() -> tuple[RateLimiter, FakeClock]:
    clock = FakeClock()
    return RateLimiter(clock=clock, sleep=clock.sleep), clock


async def test_bucket_waits_for_exhausted_reset() -> None:
    bucket, clock = make_bucket()

    async with bucket.slot():
        bucket.update(remaining=0, reset_after=5.0)

    async with bucket.slot():
        pass

    assert clock.slept == [pytest.approx(5.0)]


async def test_bucket_waits_for_explicit_hold() -> None:
    bucket, clock = make_bucket()

    async with bucket.slot():
        bucket.hold(2.0)

    async with bucket.slot():
        pass

    assert clock.slept == [pytest.approx(2.0)]


async def test_same_route_reuses_bucket() -> None:
    limiter, _ = make_limiter()

    async with limiter.slot("GET", "/channels/1/messages") as first:
        pass
    async with limiter.slot("GET", "/channels/1/messages") as second:
        pass

    assert first is second


async def test_different_major_resources_get_independent_buckets() -> None:
    limiter, _ = make_limiter()

    async with limiter.slot("GET", "/channels/1/messages") as first:
        pass
    async with limiter.slot("GET", "/channels/2/messages") as second:
        pass

    assert first is not second


async def test_learned_bucket_hash_merges_routes() -> None:
    limiter, _ = make_limiter()

    limiter.learn("GET", "/guilds/1/members/9", "shared")
    limiter.learn("GET", "/guilds/1/members/search", "shared")

    async with limiter.slot("GET", "/guilds/1/members/9") as first:
        pass
    async with limiter.slot("GET", "/guilds/1/members/search") as second:
        pass

    assert first is second


async def test_global_hold_does_not_block_interaction_routes() -> None:
    limiter, clock = make_limiter()
    limiter.hold_global(2.0)

    async with limiter.slot("GET", "/users/@me"):
        pass
    async with limiter.slot(
        "POST", "/interactions/1/token/callback", global_limited=False
    ):
        pass

    assert clock.slept == [pytest.approx(2.0)]


async def test_global_window_limits_requests() -> None:
    limiter, clock = make_limiter()

    for _ in range(RateLimiter.GLOBAL_LIMIT):
        async with limiter.slot("GET", "/users/@me"):
            pass
    async with limiter.slot("GET", "/users/@me"):
        pass

    assert clock.slept == [pytest.approx(RateLimiter.GLOBAL_WINDOW)]
