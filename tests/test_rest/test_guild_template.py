import pytest

from zcord.http.rest import (
    create_guild_template,
    get_guild_template,
    get_guild_templates,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport


async def test_get_guild_template() -> None:
    transport = MockTransport(
        {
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
    )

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
    transport = MockTransport(
        [
            {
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
        ]
    )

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
    transport = MockTransport(
        {
            "code": "hgM48avKZqhW",
            "name": "My Template",
            "description": "A template",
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
    )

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
