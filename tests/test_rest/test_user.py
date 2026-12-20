from zcord import MISSING
from zcord.enums import PremiumType
from zcord.http.rest import get_current_user, get_user
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

USER_PAYLOAD = {
    "id": "80351110224678912",
    "username": "Nelly",
    "global_name": None,
    "discriminator": "1337",
    "avatar": "8342729096ea3675442027381ff50dfe",
    "verified": True,
    "email": "nelly@discord.com",
    "flags": 64,
    "banner": "06c16474723fe537c283b8efa61a30c8",
    "accent_color": 16711680,
    "premium_type": 0,
    "public_flags": 64,
    "avatar_decoration_data": {
        "sku_id": "1144058844004233369",
        "asset": "a_fed43ab12698df65902ba06727e20c0e",
    },
}


async def test_get_current_user() -> None:
    transport = MockTransport(USER_PAYLOAD)

    user = await get_current_user(transport)  # ty: ignore[invalid-argument-type]

    assert transport.last[:2] == ("GET", "/users/@me")
    assert isinstance(user.id, Snowflake)
    assert user.id == 80351110224678912
    assert user.username == "Nelly"
    assert user.global_name is None
    assert user.accent_color == 16711680
    assert user.premium_type is PremiumType.NONE
    assert user.avatar_decoration_data is not MISSING
    assert user.avatar_decoration_data is not None
    assert user.avatar_decoration_data.sku_id == 1144058844004233369


async def test_get_user() -> None:
    transport = MockTransport(USER_PAYLOAD)

    user = await get_user(transport, 80351110224678912)  # ty: ignore[invalid-argument-type]

    assert transport.last == (
        "GET",
        "/users/80351110224678912",
        {},
    )
    assert user.id == 80351110224678912
