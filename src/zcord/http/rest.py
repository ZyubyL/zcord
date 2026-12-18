"""Discord REST API."""

from typing import TYPE_CHECKING, Any, TypeVar

from zcord import errors
from zcord.missing import MISSING
from zcord.models.application import Application
from zcord.models.base import Model
from zcord.models.user import User

if TYPE_CHECKING:
    from collections.abc import Mapping

    from zcord.http.transport import Transport
    from zcord.snowflake import Snowflake

__all__ = (
    "get_current_bot_application_information",
    "get_current_user",
    "get_user",
)

T = TypeVar("T", bound=Model)


async def _request_dict(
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


async def _get_model[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> T:
    """Perform a request and parse the body into a model."""
    body = await _request_dict(transport, method, path, **kwargs)
    return model._from_payload(body)


async def get_current_bot_application_information(
    transport: Transport,
) -> Application:
    """Get the bot's application object.

    https://docs.discord.com/developers/topics/oauth2#get-current-bot-application-information
    """
    return await _get_model(
        transport, Application, "GET", "/oauth2/applications/@me"
    )


async def get_current_user(transport: Transport) -> User:
    """Get the user object of the requester's account."""
    return await _get_model(transport, User, "GET", "/users/@me")


async def get_user(transport: Transport, user_id: int | Snowflake) -> User:
    """Get a user object for a given user ID."""
    return await _get_model(transport, User, "GET", f"/users/{user_id}")
