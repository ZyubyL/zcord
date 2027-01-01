import pytest

from zcord.http.rest import (
    create_guild_template,
    delete_guild_template,
    get_guild_template,
    get_guild_templates,
    modify_guild_template,
    sync_guild_template,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

_TEMPLATE = {
    "code": "hgM48avKZqhW",
    "name": "My Template",
    "description": None,
    "usage_count": 0,
    "creator_id": "1",
    "creator": {
        "id": "1",
        "username": "alice",
        "discriminator": "0",
        "avatar": None,
    },
    "created_at": "2024-01-01T00:00:00+00:00",
    "updated_at": "2024-01-01T00:00:00+00:00",
    "source_guild_id": "2",
    "serialized_source_guild": {
        "id": "2",
        "name": "Source Guild",
    },
    "is_dirty": None,
}


async def test_get_guild_template() -> None:
    transport = MockTransport(_TEMPLATE)

    template = await get_guild_template(
        transport,  # ty: ignore[invalid-argument-type]
        "hgM48avKZqhW",
    )

    assert transport.last == (
        "GET",
        "/guilds/templates/hgM48avKZqhW",
        {},
    )
    assert template.code == "hgM48avKZqhW"
    assert template.source_guild_id == Snowflake(2)
    assert template.creator.id == Snowflake(1)


async def test_get_guild_templates() -> None:
    transport = MockTransport([_TEMPLATE])

    templates = await get_guild_templates(
        transport,  # ty: ignore[invalid-argument-type]
        2,
    )

    assert transport.last == (
        "GET",
        "/guilds/2/templates",
        {},
    )
    assert len(templates) == 1
    assert templates[0].code == "hgM48avKZqhW"
    assert templates[0].source_guild_id == Snowflake(2)


async def test_create_guild_template() -> None:
    transport = MockTransport(_TEMPLATE | {"description": "A template"})

    template = await create_guild_template(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        name="My Template",
        description="A template",
    )

    assert transport.last == (
        "POST",
        "/guilds/2/templates",
        {"json": {"name": "My Template", "description": "A template"}},
    )
    assert template.code == "hgM48avKZqhW"
    assert template.description == "A template"


async def test_create_guild_template_invalid_lengths() -> None:
    transport = MockTransport({})

    with pytest.raises(ValueError, match="name"):
        await create_guild_template(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            name="",
        )

    with pytest.raises(ValueError, match="description"):
        await create_guild_template(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            name="Valid",
            description="x" * 121,
        )


async def test_sync_guild_template() -> None:
    transport = MockTransport(_TEMPLATE | {"is_dirty": False})

    template = await sync_guild_template(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        "hgM48avKZqhW",
    )

    assert transport.last == (
        "PUT",
        "/guilds/2/templates/hgM48avKZqhW",
        {},
    )
    assert template.code == "hgM48avKZqhW"
    assert template.is_dirty is False


async def test_modify_guild_template() -> None:
    transport = MockTransport(
        _TEMPLATE | {"name": "Updated", "description": "New description"}
    )

    template = await modify_guild_template(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        "hgM48avKZqhW",
        name="Updated",
        description="New description",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/2/templates/hgM48avKZqhW",
        {"json": {"name": "Updated", "description": "New description"}},
    )
    assert template.name == "Updated"
    assert template.description == "New description"


async def test_modify_guild_template_invalid_lengths() -> None:
    transport = MockTransport({})

    with pytest.raises(ValueError, match="name"):
        await modify_guild_template(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            "hgM48avKZqhW",
            name="",
        )

    with pytest.raises(ValueError, match="description"):
        await modify_guild_template(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            "hgM48avKZqhW",
            description="x" * 121,
        )


async def test_delete_guild_template() -> None:
    transport = MockTransport(_TEMPLATE)

    template = await delete_guild_template(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        "hgM48avKZqhW",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/2/templates/hgM48avKZqhW",
        {},
    )
    assert template.code == "hgM48avKZqhW"
