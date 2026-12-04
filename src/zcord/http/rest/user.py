"""User endpoints: https://docs.discord.com/developers/resources/user"""

from typing import TYPE_CHECKING

from zcord.http.rest._common import fetch_model
from zcord.models.user import User

if TYPE_CHECKING:
    from zcord.http.transport import Transport
    from zcord.snowflake import Snowflake


async def fetch_current_user(transport: Transport) -> User:
    """Get the user object of the requester's account."""
    return await fetch_model(transport, User, "GET", "/users/@me")


async def fetch_user(transport: Transport, user_id: int | Snowflake) -> User:
    """Get a user object for a given user ID."""
    return await fetch_model(transport, User, "GET", f"/users/{user_id}")
