from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, Final
from urllib.parse import quote

import aiohttp
import orjson

from zcord import errors
from zcord._version import __version__
from zcord.missing import MISSING

from .ratelimit import Bucket, RateLimiter

if TYPE_CHECKING:
    from collections.abc import Mapping

log = logging.getLogger(__name__)

_H_BUCKET = "X-RateLimit-Bucket"
_H_REMAINING = "X-RateLimit-Remaining"
_H_RESET_AFTER = "X-RateLimit-Reset-After"
_H_RETRY_AFTER = "Retry-After"
_H_SCOPE = "X-RateLimit-Scope"

_INTERACTIONS = "/interactions/"


def _is_global_limited(path: str) -> bool:
    """Return whether this path is subject to the global rate limit."""
    return not path.startswith(_INTERACTIONS)


def _sync_headers(bucket: Bucket, headers: Mapping[str, str]) -> None:
    remaining = headers.get(_H_REMAINING)
    reset_after = headers.get(_H_RESET_AFTER)
    if remaining is not None and reset_after is not None:
        bucket.update(remaining=int(remaining), reset_after=float(reset_after))


async def _read_body(
    resp: aiohttp.ClientResponse,
) -> dict[str, Any] | list[Any] | str | None:
    if resp.status == 204:
        return None

    raw = await resp.read()
    if not raw:
        return None

    content_type = resp.headers.get("Content-Type", "")
    if "application/json" in content_type or "json" in content_type:
        try:
            body = orjson.loads(raw)
        except orjson.JSONDecodeError:
            return raw.decode("utf-8", errors="replace")
        if isinstance(body, (dict, list)):
            return body
        return str(body)

    try:
        return orjson.loads(raw)
    except orjson.JSONDecodeError:
        return raw.decode("utf-8", errors="replace")


async def _read_ratelimit(resp: aiohttp.ClientResponse) -> tuple[float, bool]:
    try:
        body = orjson.loads(await resp.read())
    except orjson.JSONDecodeError:
        body = {}
    if not isinstance(body, dict):
        body = {}

    retry_after = body.get("retry_after")
    if retry_after is None:
        retry_after = resp.headers.get(_H_RETRY_AFTER, 1.0)

    is_global = (
        body.get("global") is True or resp.headers.get(_H_SCOPE) == "global"
    )
    return float(retry_after), is_global


class HTTPClient:
    """Discord HTTP transport with bucket and global rate-limit handling."""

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
                        "DiscordBot (https://github.com/zyubyl/zcord, "
                        f"{__version__})"
                    ),
                }
            )
        return self._session

    async def close(self) -> None:
        if self._session is not None and not self._session.closed:
            await self._session.close()
        self._session = None

    async def __aenter__(self) -> HTTPClient:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any = MISSING,
        headers: Mapping[str, str] | None = None,
        reason: str | None = None,
    ) -> dict[str, Any] | list[Any] | str | None:
        """Perform an HTTP request and return the parsed response body.

        Raises:
            errors.HTTPError: The request failed or rate limits were exhausted.
        """
        log.debug("%s %s", method, path)
        url = path if path.startswith("http") else self.BASE_URL + path

        req_headers = dict(headers or {})
        if reason:
            req_headers["X-Audit-Log-Reason"] = quote(reason, safe="/ ")

        kwargs: dict[str, Any] = {}
        if params is not None:
            kwargs["params"] = params
        if json is not MISSING:
            kwargs["json"] = json
        if req_headers:
            kwargs["headers"] = req_headers

        for _ in range(self.MAX_RETRIES):
            async with (
                self._limiter.slot(
                    method,
                    path,
                    global_limited=_is_global_limited(path),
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
                        "Rate limited on %s %s (%s), retrying in %.2fs",
                        method,
                        path,
                        "global" if is_global else "bucket",
                        retry_after,
                    )
                    continue

                body = await _read_body(resp)
                if resp.ok:
                    log.debug("%s %s: %d", method, path, resp.status)
                    return body

                log.debug(
                    "%s %s: %d %s",
                    method,
                    path,
                    resp.status,
                    resp.reason,
                )
                raise errors.HTTPError(
                    status=resp.status,
                    method=method,
                    path=path,
                    body=body,
                )

        raise errors.HTTPError(
            status=429,
            method=method,
            path=path,
            body="Rate limited after max retries",
        )
