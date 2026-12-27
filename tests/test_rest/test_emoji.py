import pytest

from zcord._image_data import ImageData
from zcord.http.rest import (
    create_application_emoji,
    create_guild_emoji,
    delete_application_emoji,
    delete_guild_emoji,
    get_application_emoji,
    get_guild_emoji,
    list_application_emojis,
    list_guild_emojis,
    modify_application_emoji,
    modify_guild_emoji,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

EMOJI_PAYLOAD = {
    "id": "41771983429993937",
    "name": "LUL",
    "roles": ["41771983429993000", "41771983429993111"],
    "user": {
        "username": "Luigi",
        "discriminator": "0002",
        "id": "96008815106887111",
        "avatar": "5500909a3274e1812beb4e8de6631111",
        "public_flags": 131328,
    },
    "require_colons": True,
    "managed": False,
    "animated": False,
}


async def test_list_guild_emojis() -> None:
    transport = MockTransport([EMOJI_PAYLOAD])

    emojis = await list_guild_emojis(transport, 1)  # ty: ignore[invalid-argument-type]

    assert transport.last == ("GET", "/guilds/1/emojis", {})
    assert len(emojis) == 1
    assert emojis[0].id == Snowflake(41771983429993937)
    assert emojis[0].name == "LUL"


async def test_get_guild_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await get_guild_emoji(transport, 1, 41771983429993937)  # ty: ignore[invalid-argument-type]

    assert transport.last == (
        "GET",
        "/guilds/1/emojis/41771983429993937",
        {},
    )
    assert emoji.name == "LUL"


async def test_create_guild_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await create_guild_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        1,
        name="LUL",
        image=ImageData("png", "YWJj"),
        roles=[Snowflake(2)],
        reason="add",
    )

    assert transport.last == (
        "POST",
        "/guilds/1/emojis",
        {
            "json": {
                "name": "LUL",
                "image": "data:image/png;base64,YWJj",
                "roles": ["2"],
            },
            "reason": "add",
        },
    )
    assert emoji.id == Snowflake(41771983429993937)


async def test_create_guild_emoji_defaults_and_validation() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    await create_guild_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        1,
        name="LUL",
        image=ImageData("png", "YWJj"),
    )

    assert transport.last == (
        "POST",
        "/guilds/1/emojis",
        {
            "json": {
                "name": "LUL",
                "image": "data:image/png;base64,YWJj",
            },
            "reason": None,
        },
    )

    with pytest.raises(ValueError, match="name"):
        await create_guild_emoji(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            name="a",
            image=ImageData("png", "YWJj"),
        )


async def test_modify_guild_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await modify_guild_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        1,
        41771983429993937,
        name="LUL2",
        roles=None,
        reason="rename",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/1/emojis/41771983429993937",
        {
            "json": {"name": "LUL2", "roles": None},
            "reason": "rename",
        },
    )
    assert emoji.name == "LUL"


async def test_modify_guild_emoji_validation() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    with pytest.raises(ValueError, match="either 'name' or 'roles'"):
        await modify_guild_emoji(transport, 1, 2)  # ty: ignore[invalid-argument-type]

    with pytest.raises(ValueError, match="name"):
        await modify_guild_emoji(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            2,
            name="a",
        )


async def test_delete_guild_emoji() -> None:
    transport = MockTransport(None)

    await delete_guild_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        1,
        41771983429993937,
        reason="cleanup",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/1/emojis/41771983429993937",
        {"reason": "cleanup"},
    )


async def test_list_application_emojis() -> None:
    transport = MockTransport({"items": [EMOJI_PAYLOAD]})

    emojis = await list_application_emojis(transport, 123)  # ty: ignore[invalid-argument-type]

    assert transport.last == ("GET", "/applications/123/emojis", {})
    assert len(emojis) == 1
    assert emojis[0].id == Snowflake(41771983429993937)
    assert emojis[0].name == "LUL"


async def test_get_application_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await get_application_emoji(transport, 123, 41771983429993937)  # ty: ignore[invalid-argument-type]

    assert transport.last == (
        "GET",
        "/applications/123/emojis/41771983429993937",
        {},
    )
    assert emoji.name == "LUL"


async def test_create_application_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await create_application_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        name="LUL",
        image=ImageData("png", "YWJj"),
    )

    assert transport.last == (
        "POST",
        "/applications/123/emojis",
        {"json": {"name": "LUL", "image": "data:image/png;base64,YWJj"}},
    )
    assert emoji.id == Snowflake(41771983429993937)

    with pytest.raises(ValueError, match="name"):
        await create_application_emoji(
            transport,  # ty: ignore[invalid-argument-type]
            123,
            name="a",
            image=ImageData("png", "YWJj"),
        )


async def test_modify_application_emoji() -> None:
    transport = MockTransport(EMOJI_PAYLOAD)

    emoji = await modify_application_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        41771983429993937,
        name="LUL2",
    )

    assert transport.last == (
        "PATCH",
        "/applications/123/emojis/41771983429993937",
        {"json": {"name": "LUL2"}},
    )
    assert emoji.name == "LUL"

    with pytest.raises(ValueError, match="name"):
        await modify_application_emoji(
            transport,  # ty: ignore[invalid-argument-type]
            123,
            41771983429993937,
            name="a",
        )


async def test_delete_application_emoji() -> None:
    transport = MockTransport(None)

    await delete_application_emoji(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        41771983429993937,
    )

    assert transport.last == (
        "DELETE",
        "/applications/123/emojis/41771983429993937",
        {},
    )
