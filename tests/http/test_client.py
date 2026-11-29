from __future__ import annotations

import pytest

from zcord import errors
from zcord.http.client import HTTPClient
from zcord.http.ratelimit import RateLimiter

from .test_ratelimit import FakeClock

TOKEN = "test.token"


class MockResponse:
    def __init__(
        self,
        *,
        status: int = 200,
        body: bytes = b"",
        headers: dict[str, str] | None = None,
        content_type: str = "application/json",
        reason: str = "OK",
    ) -> None:
        self.status = status
        self.ok = status < 400
        self.reason = reason
        self.headers = {"Content-Type": content_type, **(headers or {})}
        self._body = body

    async def read(self) -> bytes:
        return self._body


class MockRequest:
    def __init__(self, response: MockResponse) -> None:
        self._response = response

    async def __aenter__(self) -> MockResponse:
        return self._response

    async def __aexit__(self, *exc: object) -> bool:
        return False


class MockSession:
    closed = False

    def __init__(self, responses: list[MockResponse]) -> None:
        self._responses = iter(responses)
        self.calls: list[dict[str, object]] = []

    def request(self, method: str, url: str, **kwargs: object) -> MockRequest:
        self.calls.append({"method": method, "url": url, **kwargs})
        return MockRequest(next(self._responses))


def make_client(
    responses: list[MockResponse],
) -> tuple[HTTPClient, MockSession, FakeClock]:
    clock = FakeClock()
    client = HTTPClient(
        TOKEN, limiter=RateLimiter(clock=clock, sleep=clock.sleep)
    )
    session = MockSession(responses)
    client._session = session  # ty: ignore[invalid-assignment]
    return client, session, clock


async def test_request_returns_parsed_json_body() -> None:
    client, session, _ = make_client(
        [MockResponse(body=b'{"id": "123", "name": "ok"}')]
    )

    body = await client.request("GET", "/users/@me")

    assert body == {"id": "123", "name": "ok"}
    assert session.calls[0]["url"] == "https://discord.com/api/v10/users/@me"


async def test_request_returns_none_on_204() -> None:
    client, _, _ = make_client([MockResponse(status=204, body=b"")])

    body = await client.request("DELETE", "/channels/1/messages/2")

    assert body is None


async def test_request_raises_structured_http_error() -> None:
    client, _, _ = make_client(
        [
            MockResponse(
                status=400,
                reason="Bad Request",
                body=(
                    b'{"code": 50035, "message": "Invalid Form Body", '
                    b'"errors": {"name": {"_errors": []}}}'
                ),
            )
        ]
    )

    with pytest.raises(errors.HTTPError) as exc:
        await client.request("POST", "/guilds/1/channels")

    err = exc.value
    assert err.status == 400
    assert err.code == 50035
    assert err.text == "Invalid Form Body"
    assert err.errors == {"name": {"_errors": []}}
    assert err.method == "POST"
    assert err.path == "/guilds/1/channels"


async def test_request_retries_after_bucket_429() -> None:
    client, _, clock = make_client(
        [
            MockResponse(
                status=429,
                reason="Too Many Requests",
                body=b'{"retry_after": 2.0, "global": false}',
            ),
            MockResponse(body=b'{"ok": true}'),
        ]
    )

    body = await client.request("GET", "/users/@me")

    assert body == {"ok": True}
    assert clock.slept == [pytest.approx(2.0)]


async def test_request_raises_after_exhausting_429_retries() -> None:
    responses = [
        MockResponse(
            status=429,
            reason="Too Many Requests",
            body=b'{"retry_after": 1.0, "global": true}',
        )
        for _ in range(HTTPClient.MAX_RETRIES)
    ]
    client, _, clock = make_client(responses)

    with pytest.raises(errors.HTTPError) as exc:
        await client.request("GET", "/users/@me")

    assert exc.value.status == 429
    assert exc.value.text is not None
    assert "max retries" in exc.value.text.lower()
    assert clock.slept == [pytest.approx(1.0)] * HTTPClient.MAX_RETRIES


async def test_request_sends_reason_header() -> None:
    client, session, _ = make_client([MockResponse(status=204, body=b"")])

    await client.request(
        "DELETE", "/channels/1/messages/2", reason="cleanup / audit"
    )

    headers = session.calls[0].get("headers")
    assert isinstance(headers, dict)
    assert headers["X-Audit-Log-Reason"] == "cleanup%20/%20audit"
