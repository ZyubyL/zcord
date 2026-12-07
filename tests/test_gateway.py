import asyncio
from compression import zstd

import aiohttp
import orjson
import pytest

from zcord.enums.gateway import GatewayOpcode
from zcord.errors import GatewayReconnectError
from zcord.gateway import Backoff, Gateway, Heartbeat, ZstdStream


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


class FakeMsg:
    def __init__(self, type, data=b""):
        self.type = type
        self.data = data


class FakeWS:
    def __init__(self, messages: list[FakeMsg]):
        self._messages = messages
        self.closed = False
        self.close_code = None
        self.sent = []

    def __aiter__(self):
        return self

    async def __anext__(self):
        if not self._messages:
            raise StopAsyncIteration
        return self._messages.pop(0)

    async def send_bytes(self, data):
        self.sent.append(orjson.loads(data))

    async def close(self, code=1000):
        self.closed = True
        self.close_code = code


class BlockingWS(FakeWS):
    def __init__(self, messages: list[FakeMsg] | None = None) -> None:
        super().__init__(messages or [])
        self._closed = asyncio.Event()

    async def __anext__(self):
        if self._messages:
            return self._messages.pop(0)
        await self._closed.wait()
        raise StopAsyncIteration

    async def close(self, code=1000):
        await super().close(code)
        self._closed.set()


async def test_gateway_hello_identifies_and_dispatch_ready():
    hello = FakeMsg(
        aiohttp.WSMsgType.TEXT,
        orjson.dumps(
            {"op": GatewayOpcode.HELLO, "d": {"heartbeat_interval": 41250}}
        ),
    )
    ready = FakeMsg(
        aiohttp.WSMsgType.TEXT,
        orjson.dumps(
            {
                "op": GatewayOpcode.DISPATCH,
                "t": "READY",
                "s": 1,
                "d": {
                    "session_id": "abc",
                    "resume_gateway_url": "wss://resume",
                },
            }
        ),
    )
    ws = FakeWS([hello, ready])
    gw = Gateway("token", intents=69)
    gw._ws = ws  # ty: ignore[invalid-assignment]

    dispatch = await gw.receive()
    assert dispatch is not None
    assert dispatch["t"] == "READY"
    assert gw.seq == 1
    assert ws.sent[0]["op"] == GatewayOpcode.IDENTIFY
    assert gw._heartbeat._task is not None

    await gw.close()


async def test_gateway_invalid_session_non_resumable_clears_state():
    ws = FakeWS(
        [
            FakeMsg(
                aiohttp.WSMsgType.TEXT,
                orjson.dumps({"op": GatewayOpcode.INVALID_SESSION, "d": False}),
            )
        ]
    )
    gw = Gateway("token", intents=69)
    gw._ws = ws  # ty: ignore[invalid-assignment]
    gw._session_id = "old"
    gw._seq = 10
    gw._resume_gateway_url = "wss://resume"

    with pytest.raises(GatewayReconnectError) as exc:
        await gw.receive()
    assert exc.value.resumable is False
    assert gw._session_id is None
    assert gw.seq is None

    await gw.close()


async def test_gateway_heartbeat_timeout_signals_reconnect():
    ws = BlockingWS()
    gw = Gateway("token", intents=69)
    gw._ws = ws  # ty: ignore[invalid-assignment]
    gw._heartbeat = Heartbeat(
        send=gw.heartbeat,
        on_timeout=gw._on_heartbeat_timeout,
        rng=lambda: 0.0,
        sleep=asyncio.sleep,
        timeout=asyncio.timeout,
    )
    await gw._heartbeat.start(0.01)
    result = await gw.receive()

    assert result is None
    assert ws.close_code == 4000

    await gw.close()
