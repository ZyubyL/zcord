from __future__ import annotations

from typing import TYPE_CHECKING, Any, SupportsInt, TypeVar

from zcord import errors
from zcord.api.model import Model
from zcord.missing import MISSING

if TYPE_CHECKING:
    from collections.abc import Mapping

    from zcord.http.client import HTTPClient

T = TypeVar("T", bound=Model)


def snowflake(value: SupportsInt) -> int:
    """Normalize a snowflake-like value to an integer."""

    return int(value)


def clean_params(**params: Any) -> dict[str, Any]:
    """Build query params, dropping MISSING and normalizing Discord values."""
    cleaned: dict[str, Any] = {}
    for key, value in params.items():
        if value is MISSING:
            continue
        if isinstance(value, bool):
            cleaned[key] = str(value).lower()
        else:
            cleaned[key] = (
                int(value)
                if hasattr(value, "__int__")
                and not isinstance(value, (int, bool))
                else value
            )
    return cleaned


def mutually_exclusive(**params: Any) -> None:
    """Raise if more than one mutually exclusive parameter is provided."""
    passed = [name for name, value in params.items() if value is not MISSING]
    if len(passed) > 1:
        raise errors.MutuallyExclusiveParamsError(
            f"Expected only one of {', '.join(params)}; got {', '.join(passed)}"
        )


async def request_dict(
    http: HTTPClient,
    method: str,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    json: Any = MISSING,
    reason: str | None = None,
) -> dict[str, Any]:
    body = await http.request(
        method, path, params=params, json=json, reason=reason
    )
    if not isinstance(body, dict):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def request_list(
    http: HTTPClient,
    method: str,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    json: Any = MISSING,
    reason: str | None = None,
) -> list[Any]:
    body = await http.request(
        method, path, params=params, json=json, reason=reason
    )
    if not isinstance(body, list):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def fetch_model[T: Model](
    http: HTTPClient,
    model: type[T],
    method: str,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    json: Any = MISSING,
    reason: str | None = None,
) -> T:
    body = await request_dict(
        http, method, path, params=params, json=json, reason=reason
    )
    return model._from_payload(body)


async def fetch_models[T: Model](
    http: HTTPClient,
    model: type[T],
    method: str,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    json: Any = MISSING,
    reason: str | None = None,
) -> list[T]:
    body = await request_list(
        http, method, path, params=params, json=json, reason=reason
    )
    return [model._from_payload(item) for item in body]
