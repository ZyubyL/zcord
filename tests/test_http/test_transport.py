import pytest

from zcord import errors
from zcord.http.ratelimit import RateLimiter
from zcord.http.transport import Transport

from .test_ratelimit import FakeClock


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

    def __init__(self, response: list[MockResponse]) -> None:
        self._responses = iter(response)
        self.calls: list[dict] = []

    def request(self, method: str, url: str, **kwargs) -> MockRequest:
        self.calls.append({"method": method, "url": url, **kwargs})
        return MockRequest(next(self._responses))


def make_transport(
    responses: list[MockResponse],
) -> tuple[Transport, MockSession, FakeClock]:
    clock = FakeClock()
    transport = Transport(
        "token", limiter=RateLimiter(clock=clock, sleep=clock.sleep)
    )
    session = MockSession(responses)
    setattr(transport, "_session", session)  # noqa: B010
    return transport, session, clock


async def test_request_returns_parsed_json_body():
    transport, session, _ = make_transport(
        [MockResponse(body=b'{"id": "1", "name": "ok"}')]
    )

    body = await transport.request("GET", "/users/@me")

    assert body == {"id": "1", "name": "ok"}
    assert session.calls[0]["url"] == "https://discord.com/api/v10/users/@me"


async def test_request_returns_none_on_204():
    transport, _, _ = make_transport([MockResponse(status=204)])

    assert await transport.request("DELETE", "/channels/1/messages/2") is None


async def test_request_returns_raw_bytes():
    transport, session, _ = make_transport(
        [MockResponse(body=b"\x89PNG\r\n\x1a\n", content_type="image/png")]
    )

    body = await transport.request(
        "GET",
        "/guilds/1/widget.png",
        raw=True,
        params={"style": "shield"},
    )

    assert body == b"\x89PNG\r\n\x1a\n"
    assert (
        session.calls[0]["url"]
        == "https://discord.com/api/v10/guilds/1/widget.png"
    )
    assert session.calls[0]["params"] == {"style": "shield"}


async def test_request_raises_structured_http_error():
    transport, _, _ = make_transport(
        [
            MockResponse(
                status=400,
                reason="Bad Request",
                body=(
                    b"""
                    {
                        "code": 50035,
                        "message": "Invalid Form Body",
                        "errors": {
                            "name": {
                                "_errors": []
                            }
                        }
                    }
                    """
                ),
            )
        ]
    )

    with pytest.raises(errors.HTTPError) as exc:
        await transport.request("POST", "/guilds/1/channels")

    assert exc.value.status == 400
    assert exc.value.code == 50035
    assert exc.value.text == "Invalid Form Body"
    assert exc.value.errors == {"name": {"_errors": []}}
    assert exc.value.method == "POST"
    assert exc.value.path == "/guilds/1/channels"


async def test_request_retries_after_bucket_429():
    transport, _, clock = make_transport(
        [
            MockResponse(
                status=429,
                reason="Too Many Requests",
                body=b'{"retry_after": 2.0, "global": false}',
            ),
            MockResponse(body=b'{"ok": true}'),
        ]
    )

    body = await transport.request("GET", "/users/@me")

    assert body == {"ok": True}
    assert clock.slept == [pytest.approx(2.0)]


async def test_request_retries_after_global_429():
    transport, _, clock = make_transport(
        [
            MockResponse(
                status=429,
                reason="Too Many Requests",
                body=b'{"retry_after": 2.0, "global": true}',
            ),
            MockResponse(body=b'{"ok": true}'),
        ]
    )

    body = await transport.request("GET", "/users/@me")

    assert body == {"ok": True}
    assert clock.slept == [pytest.approx(2.0)]


async def test_request_raises_after_exhausting_429_retries():
    responses = [
        MockResponse(
            status=429,
            reason="Too Many Requests",
            body=b'{"retry_after": 1.0, "global": true}',
        )
        for _ in range(Transport.MAX_RETRIES)
    ]
    transport, _, clock = make_transport(responses)

    with pytest.raises(errors.HTTPError) as exc:
        await transport.request("GET", "/users/@me")

    assert exc.value.status == 429
    assert exc.value.text is not None
    assert "max retries" in exc.value.text.lower()

    # NOTE: Since we sleep before retrying, we only sleep twice in 3 requests
    assert clock.slept == [pytest.approx(1.0)] * (Transport.MAX_RETRIES - 1)


async def test_request_sends_reason_header():
    transport, session, _ = make_transport([MockResponse(status=204)])

    await transport.request(
        "DELETE", "/channels/1/messages/2", reason="cleanup"
    )

    headers = session.calls[0].get("headers")
    assert isinstance(headers, dict)
    assert headers["X-Audit-Log-Reason"] == "cleanup"


async def test_request_sends_multipart_file():
    from zcord._file import File

    transport, session, _ = make_transport([MockResponse(body=b'{"ok": true}')])

    body = await transport.request(
        "POST",
        "/channels/1/invites",
        json={"max_age": 0},
        files={
            "target_users_file": File(
                b"id\n1\n", "users.csv", content_type="text/csv"
            )
        },
    )

    assert body == {"ok": True}
    call = session.calls[0]
    assert "json" not in call
    fields = list(call["data"]._fields)
    assert fields[0][0]["name"] == "payload_json"
    assert fields[0][2] == '{"max_age":0}'
    assert fields[1][0]["name"] == "target_users_file"
    assert fields[1][0]["filename"] == "users.csv"
    assert fields[1][2] == b"id\n1\n"


async def test_request_rebuilds_multipart_form_on_retry():
    from zcord._file import File

    transport, session, _ = make_transport(
        [
            MockResponse(
                status=429,
                reason="Too Many Requests",
                body=b'{"retry_after": 1.0, "global": false}',
            ),
            MockResponse(body=b'{"ok": true}'),
        ]
    )

    body = await transport.request(
        "POST",
        "/channels/1/invites",
        json={"max_age": 0},
        files={"target_users_file": File(b"id\n1\n", "users.csv")},
    )

    assert body == {"ok": True}
    assert len(session.calls) == 2
    first = list(session.calls[0]["data"]._fields)
    second = list(session.calls[1]["data"]._fields)
    assert session.calls[0]["data"] is not session.calls[1]["data"]
    assert first[0][0]["name"] == "payload_json"
    assert first[0][2] == '{"max_age":0}'
    assert first[1][0]["name"] == "target_users_file"
    assert first[1][2] == b"id\n1\n"
    assert second[0][0]["name"] == "payload_json"
    assert second[0][2] == '{"max_age":0}'
    assert second[1][0]["name"] == "target_users_file"
    assert second[1][2] == b"id\n1\n"


async def test_request_rejects_content_type_with_files():
    from zcord._file import File

    transport, session, _ = make_transport([MockResponse(status=204)])

    with pytest.raises(ValueError, match="Content-Type"):
        await transport.request(
            "POST",
            "/channels/1/invites",
            files={"target_users_file": File(b"x", "x.csv")},
            headers={"Content-Type": "application/json"},
        )

    assert session.calls == []
