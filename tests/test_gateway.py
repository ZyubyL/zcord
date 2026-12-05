import asyncio
from compression import zstd

from zcord.gateway import Backoff, Heartbeat, ZstdStream


def _frame(payload: bytes) -> bytes:
    compressor = zstd.ZstdCompressor()
    return compressor.compress(payload) + compressor.flush()


def test_zstd_stream_decodes_complete_frame():
    stream = ZstdStream()
    assert stream.feed(_frame(b'{"op":10}')) == [b'{"op":10}']


def test_zstd_stream_buffers_split_frame():
    stream = ZstdStream()
    frame = _frame(b'{"op":10}')
    assert stream.feed(frame[:5]) == []
    assert stream.feed(frame[5:]) == [b'{"op":10}']


def test_zstd_stream_decodes_back_to_back_frames():
    stream = ZstdStream()
    assert stream.feed(_frame(b'{"op":10}')) == [b'{"op":10}']
    assert stream.feed(_frame(b'{"op":11}')) == [b'{"op":11}']


def test_zstd_stream_decodes_multiple_frames_in_one_chunk():
    stream = ZstdStream()
    chunk = _frame(b'{"op":10}') + _frame(b'{"op":11}')
    assert stream.feed(chunk) == [b'{"op":10}', b'{"op":11}']


def test_zstd_stream_reset_clears_partial_buffer():
    stream = ZstdStream()
    frame = _frame(b'{"op":10}')
    assert stream.feed(frame[:5]) == []
    stream.reset()
    assert stream.feed(_frame(b'{"op":11}')) == [b'{"op":11}']


def test_backoff_delay_increases_resets_and_caps():
    backoff = Backoff(rng=lambda: 0.0)
    assert backoff.reconnect_delay == 0.0
    backoff.increase_delay()
    assert backoff.reconnect_delay == 1.0
    for _ in range(100):
        backoff.increase_delay()
    assert backoff.reconnect_delay == Backoff.DELAY_CAP
    backoff.reset_delay()
    assert backoff.reconnect_delay == 0.0


def test_backoff_tracks_connect_failures():
    backoff = Backoff(rng=lambda: 0.0)
    assert backoff.connect_failures == 0
    for _ in range(Backoff.MAX_CONNECT_FAILURES - 1):
        assert backoff.record_connect_failure() is False
    assert backoff.record_connect_failure() is True
    backoff.record_connect_success()
    assert backoff.connect_failures == 0


async def test_heartbeat_sends_and_acks():
    sent = asyncio.Event()
    count = 0

    async def send() -> None:
        nonlocal count
        count += 1
        sent.set()

    async def on_timeout() -> None:
        raise AssertionError("heartbeat timed out")

    hb = Heartbeat(
        send=send,
        on_timeout=on_timeout,
        rng=lambda: 0.0,
        sleep=asyncio.sleep,
        timeout=asyncio.timeout,
    )
    await hb.start(0.05)
    await asyncio.wait_for(sent.wait(), timeout=0.2)
    hb.ack()
    sent.clear()
    await asyncio.wait_for(sent.wait(), timeout=0.2)
    await hb.stop()
    assert count >= 2


async def test_heartbeat_times_out_without_ack():
    timed_out = asyncio.Event()

    async def send() -> None:
        return None

    async def on_timeout() -> None:
        timed_out.set()

    hb = Heartbeat(
        send=send,
        on_timeout=on_timeout,
        rng=lambda: 0.0,
        sleep=asyncio.sleep,
        timeout=asyncio.timeout,
    )
    await hb.start(0.01)
    await asyncio.wait_for(timed_out.wait(), timeout=0.2)
    assert timed_out.is_set()


async def test_heartbeat_start_clears_stale_ack():
    timed_out = asyncio.Event()

    async def send() -> None:
        return None

    async def on_timeout() -> None:
        timed_out.set()

    hb = Heartbeat(
        send=send,
        on_timeout=on_timeout,
        rng=lambda: 0.0,
        sleep=asyncio.sleep,
        timeout=asyncio.timeout,
    )
    hb.ack()  # stale ack from previous session
    await hb.start(0.01)
    await asyncio.wait_for(timed_out.wait(), timeout=0.2)
    assert timed_out.is_set()
