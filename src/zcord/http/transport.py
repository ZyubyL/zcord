import logging
from typing import TYPE_CHECKING, Any, Final
from urllib.parse import quote

import aiohttp

from zcord import _json, errors
from zcord.missing import MISSING

from .ratelimit import Bucket, RateLimiter

if TYPE_CHECKING:
    from collections.abc import Mapping

    from zcord._file import File

type Body = dict[str, Any] | list[Any] | str | bytes | None

log = logging.getLogger(__name__)

_H_BUCKET = "X-RateLimit-Bucket"
_H_REMAINING = "X-RateLimit-Remaining"
_H_RESET_AFTER = "X-RateLimit-Reset-After"
_H_RETRY_AFTER = "Retry-After"
_H_SCOPE = "X-RateLimit-Scope"

_INTERACTIONS = "/interactions/"


def _is_global_limited(path: str) -> bool:
    """Whether this path is subject to the global rate limit."""
    return not path.startswith(_INTERACTIONS)


def _sync_headers(bucket: Bucket, headers: Mapping[str, str]) -> None:
    remaining = headers.get(_H_REMAINING)
    reset_after = headers.get(_H_RESET_AFTER)
    if remaining is not None and reset_after is not None:
        bucket.update(remaining=int(remaining), reset_after=float(reset_after))


async def _read_body(resp: aiohttp.ClientResponse) -> Body:
    if resp.status == 204:
        return None

    if not (raw := await resp.read()):
        return None

    if "json" in resp.headers.get("Content-Type", ""):
        try:
            body = _json.loads(raw)
        except _json.JSONDecodeError:
            return raw.decode("utf-8", errors="replace")
        if isinstance(body, (dict, list)):
            return body
        return str(body)

    try:
        return _json.loads(raw)
    except _json.JSONDecodeError:
        return raw.decode("utf-8", errors="replace")


async def _read_ratelimit(resp: aiohttp.ClientResponse) -> tuple[float, bool]:
    body: dict[str, Any] = {}
    try:
        body = _json.loads(await resp.read())
    except _json.JSONDecodeError:
        body = {}
    if not isinstance(body, dict):
        body = {}

    if (retry_after := body.get("retry_after")) is None:
        retry_after = resp.headers.get(_H_RETRY_AFTER, 1.0)
    if not isinstance(retry_after, (str, bytes, bytearray, int, float)):
        retry_after = 1.0

    is_global = (
        body.get("global") is True or resp.headers.get(_H_SCOPE) == "global"
    )
    return float(retry_after), is_global


class Transport:
    """Discord HTTP transport with bucket and global state limit handling."""

    BASE_URL = "https://discord.com/api/v10"
    MAX_RETRIES: Final = 3

    def __init__(
        self,
        token: str,
        *,
        limiter: RateLimiter | None = None,
        session: aiohttp.ClientSession | None = None,
    ) -> None:
        self._token = token
        self._limiter = limiter or RateLimiter()
        self._session = session

    @property
    def session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                headers={
                    "Authorization": f"Bot {self._token}",
                    "User-Agent": (
                        "DiscordBot (http://github.com/zyubyl/zcord)"
                    ),
                }
            )
        return self._session

    async def close(self) -> None:
        if self._session is not None and not self._session.closed:
            await self._session.close()
        self._session = None

    async def __aenter__(self) -> Transport:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None | MISSING = MISSING,
        json: Any = MISSING,
        files: Mapping[str, File] | None = None,
        headers: Mapping[str, str] | None = None,
        raw: bool = False,
        reason: str | None = None,
    ) -> Body:
        """Perform an HTTP request and return the parsed response body.

        Raises:
            errors.HTTPError:
                The request failed of rate limits were exhausted.
        """
        log.debug("%s %s", method, path)
        url = path if path.startswith("http") else self.BASE_URL + path

        req_headers = dict(headers or {})
        if reason:
            req_headers["X-Audit-Log-Reason"] = quote(reason, safe="/ ")
        if files:
            effective_headers = dict(getattr(self.session, "headers", {}))
            effective_headers.update(req_headers)
            if any(k.lower() == "content-type" for k in effective_headers):
                raise ValueError(
                    "Content-Type is set by aiohttp when files are sent."
                )

        base_kwargs: dict[str, Any] = {}
        if params is not None and params is not MISSING:
            base_kwargs["params"] = params
        if req_headers:
            base_kwargs["headers"] = req_headers

        for _ in range(self.MAX_RETRIES):
            kwargs = dict(base_kwargs)
            if files:
                form = aiohttp.FormData()
                if json is not MISSING:
                    form.add_field(
                        "payload_json",
                        _json.dumps(json).decode(),
                        content_type="application/json",
                    )
                for name, file in files.items():
                    form.add_field(
                        name,
                        file.data,
                        filename=file.filename,
                        content_type=file.content_type,
                    )
                kwargs["data"] = form
            elif json is not MISSING:
                kwargs["json"] = json
            async with (
                self._limiter.slot(
                    method, path, global_limited=_is_global_limited(path)
                ) as bucket,
                self.session.request(method, url, **kwargs) as resp,
            ):
                self._limiter.learn(method, path, resp.headers.get(_H_BUCKET))
                _sync_headers(bucket, resp.headers)
                if resp.status == 429:
                    retry_after, is_global = await _read_ratelimit(resp)
                    if is_global:
                        self._limiter.hold_global(retry_after)
                    else:
                        bucket.hold(retry_after)
                    log.warning(
                        "rate limited on %s %s (%s), retrying in %.2fs",
                        method,
                        path,
                        "global" if is_global else "bucket",
                        retry_after,
                    )
                    continue
                body = (
                    await resp.read()
                    if (raw and resp.ok)
                    else await _read_body(resp)
                )
                if resp.ok:
                    log.debug("%s %s: %d", method, path, resp.status)
                    return body

                log.debug(
                    "%s %s: %d %s", method, path, resp.status, resp.reason
                )
                raise errors.HTTPError(
                    status=resp.status, method=method, path=path, body=body
                )
        raise errors.HTTPError(
            status=429,
            method=method,
            path=path,
            body="rate limited after max retries",
        )
