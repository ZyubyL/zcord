from zcord import MISSING
from zcord.enums.user import PremiumType
from zcord.http.rest import user as rest_user
from zcord.snowflake import Snowflake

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


class FakeTransport:
    def __init__(self, body: dict) -> None:
        self.body = body
        self.last: tuple[str, str, dict] | None = None

    async def request(self, method: str, path: str, **kwargs) -> dict:
        self.last = (method, path, kwargs)
        return self.body


async def test_fetch_current_user_parses_user_object():
    transport = FakeTransport(USER_PAYLOAD)

    user = await rest_user.fetch_current_user(transport)  # ty: ignore[invalid-argument-type]

    assert isinstance(user.id, Snowflake)
    assert user.id == 80351110224678912
    assert user.username == "Nelly"
    assert user.global_name is None
    assert user.accent_color == 16711680
    assert user.premium_type is PremiumType.NONE
    assert user.avatar_decoration_data is not None
    assert user.avatar_decoration_data is not MISSING
    assert user.avatar_decoration_data.sku_id == 1144058844004233369
    assert transport.last is not None
    assert transport.last[:2] == ("GET", "/users/@me")


async def test_fetch_user_builds_path_from_id():
    transport = FakeTransport(USER_PAYLOAD)
    user = await rest_user.fetch_user(transport, 80351110224678912)  # ty: ignore[invalid-argument-type]

    assert user.id == 80351110224678912
    assert transport.last is not None
    assert transport.last[1] == "/users/80351110224678912"
