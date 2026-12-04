"""Shared helpers for REST functions."""

from typing import TYPE_CHECKING, Any, TypeVar

from zcord import errors
from zcord.missing import MISSING
from zcord.models.base import Model

if TYPE_CHECKING:
    from collections.abc import Mapping

    from zcord.http.transport import Transport

T = TypeVar("T", bound=Model)


async def request_dict(
    transport: Transport,
    method: str,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    json: Any = MISSING,
    reason: str | None = None,
) -> dict[str, Any]:
    """Perform a request and require a dict body."""
    body = await transport.request(
        method, path, params=params, json=json, reason=reason
    )
    if not isinstance(body, dict):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def fetch_model[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> T:
    """Perform a request and parse the body into a model."""
    body = await request_dict(transport, method, path, **kwargs)
    return model._from_payload(body)
