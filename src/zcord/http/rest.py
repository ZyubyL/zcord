"""Discord REST API."""

from typing import TYPE_CHECKING, Any

from zcord import errors
from zcord.models.application import Application
from zcord.models.base import Model
from zcord.models.user import User

if TYPE_CHECKING:
    from zcord.http.transport import Body, Transport
    from zcord.snowflake import Snowflake

__all__ = (
    "get_current_bot_application_information",
    "get_current_user",
    "get_user",
)


async def _request(
    transport: Transport, method: str, path: str, **kwargs
) -> Body:
    return await transport.request(method, path, **kwargs)


async def _request_dict(
    transport: Transport, method: str, path: str, **kwargs
) -> dict[str, Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, dict):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _request_list(
    transport: Transport, method: str, path: str, **kwargs
) -> list[Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, list):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _model[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> T:
    return model._from_payload(
        await _request_dict(transport, method, path, **kwargs)
    )


async def _models[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> list[T]:
    return [
        model._from_payload(item)
        for item in await _request_list(transport, method, path, **kwargs)
    ]


async def get_current_bot_application_information(
    transport: Transport,
) -> Application:
    """Get the bot's application object.

    https://docs.discord.com/developers/topics/oauth2#get-current-bot-application-information
    """
    return await _model(
        transport, Application, "GET", "/oauth2/applications/@me"
    )


async def get_current_user(transport: Transport) -> User:
    """Get the user object of the requester's account."""
    return await _model(transport, User, "GET", "/users/@me")


async def get_user(transport: Transport, user_id: int | Snowflake) -> User:
    """Get a user object for a given user ID."""
    return await _model(transport, User, "GET", f"/users/{user_id}")
