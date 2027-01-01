from datetime import datetime

import pytest

from zcord.enums import (
    GuildScheduledEventEntityType,
    GuildScheduledEventPrivacyLevel,
    GuildScheduledEventStatus,
)
from zcord.http.rest import (
    create_guild_scheduled_event,
    delete_guild_scheduled_event,
    get_guild_scheduled_event,
    get_guild_scheduled_event_users,
    list_scheduled_events_for_guild,
    modify_guild_scheduled_event,
)
from zcord.models.guild_scheduled_event import GuildScheduledEventEntityMetadata
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport


async def test_list_scheduled_events_for_guild() -> None:
    transport = MockTransport(
        [
            {
                "id": "1",
                "guild_id": "2",
                "name": "Event",
                "scheduled_start_time": "2024-01-01T00:00:00+00:00",
                "privacy_level": 2,
                "status": 1,
                "entity_type": 3,
                "entity_metadata": {"location": "somewhere"},
            }
        ]
    )

    events = await list_scheduled_events_for_guild(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        with_user_count=True,
    )

    assert transport.last == (
        "GET",
        "/guilds/2/scheduled-events",
        {"params": {"with_user_count": True}},
    )
    assert len(events) == 1
    assert events[0].id == Snowflake(1)
    assert events[0].name == "Event"


async def test_create_guild_scheduled_event() -> None:
    transport = MockTransport(
        {
            "id": "1",
            "guild_id": "2",
            "name": "Launch",
            "scheduled_start_time": "2024-01-01T00:00:00+00:00",
            "scheduled_end_time": "2024-01-01T01:00:00+00:00",
            "privacy_level": 2,
            "status": 1,
            "entity_type": 3,
            "entity_metadata": {"location": "somewhere"},
        }
    )

    event = await create_guild_scheduled_event(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        name="Launch",
        privacy_level=GuildScheduledEventPrivacyLevel.GUILD_ONLY,
        scheduled_start_time=datetime.fromisoformat(
            "2024-01-01T00:00:00+00:00"
        ),
        scheduled_end_time=datetime.fromisoformat("2024-01-01T01:00:00+00:00"),
        entity_type=GuildScheduledEventEntityType.EXTERNAL,
        entity_metadata=GuildScheduledEventEntityMetadata(location="somewhere"),
        reason="plan",
    )

    assert transport.last == (
        "POST",
        "/guilds/2/scheduled-events",
        {
            "json": {
                "entity_metadata": {"location": "somewhere"},
                "name": "Launch",
                "privacy_level": 2,
                "scheduled_start_time": "2024-01-01T00:00:00+00:00",
                "scheduled_end_time": "2024-01-01T01:00:00+00:00",
                "entity_type": 3,
            },
            "reason": "plan",
        },
    )
    assert event.id == Snowflake(1)
    assert event.name == "Launch"


async def test_create_guild_scheduled_event_external_requires_fields() -> None:
    transport = MockTransport({})

    with pytest.raises(ValueError, match="entity_metadata"):
        await create_guild_scheduled_event(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            name="Launch",
            privacy_level=GuildScheduledEventPrivacyLevel.GUILD_ONLY,
            scheduled_start_time=datetime.fromisoformat(
                "2024-01-01T00:00:00+00:00"
            ),
            scheduled_end_time=datetime.fromisoformat(
                "2024-01-01T01:00:00+00:00"
            ),
            entity_type=GuildScheduledEventEntityType.EXTERNAL,
        )

    with pytest.raises(ValueError, match="scheduled_end_time"):
        await create_guild_scheduled_event(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            name="Launch",
            privacy_level=GuildScheduledEventPrivacyLevel.GUILD_ONLY,
            scheduled_start_time=datetime.fromisoformat(
                "2024-01-01T00:00:00+00:00"
            ),
            entity_type=GuildScheduledEventEntityType.EXTERNAL,
            entity_metadata=GuildScheduledEventEntityMetadata(
                location="somewhere"
            ),
        )


async def test_get_guild_scheduled_event() -> None:
    transport = MockTransport(
        {
            "id": "1",
            "guild_id": "2",
            "name": "Event",
            "scheduled_start_time": "2024-01-01T00:00:00+00:00",
            "privacy_level": 2,
            "status": 1,
            "entity_type": 3,
            "entity_metadata": {"location": "somewhere"},
        }
    )

    event = await get_guild_scheduled_event(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
        with_user_count=True,
    )

    assert transport.last == (
        "GET",
        "/guilds/2/scheduled-events/1",
        {"params": {"with_user_count": True}},
    )
    assert event.id == Snowflake(1)
    assert event.guild_id == Snowflake(2)


async def test_modify_guild_scheduled_event() -> None:
    transport = MockTransport(
        {
            "id": "1",
            "guild_id": "2",
            "name": "Launch 2",
            "scheduled_start_time": "2024-01-01T00:00:00+00:00",
            "privacy_level": 2,
            "status": 1,
            "entity_type": 2,
            "channel_id": "10",
        }
    )

    event = await modify_guild_scheduled_event(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
        name="Launch 2",
        status=GuildScheduledEventStatus.ACTIVE,
        reason="update",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/2/scheduled-events/1",
        {
            "json": {"name": "Launch 2", "status": 2},
            "reason": "update",
        },
    )
    assert event.name == "Launch 2"
    assert event.status == GuildScheduledEventStatus.SCHEDULED


async def test_modify_guild_scheduled_event_external_forces_channel_none() -> (
    None
):
    transport = MockTransport(
        {
            "id": "1",
            "guild_id": "2",
            "name": "Launch 2",
            "scheduled_start_time": "2024-01-01T00:00:00+00:00",
            "scheduled_end_time": "2024-01-01T01:00:00+00:00",
            "privacy_level": 2,
            "status": 1,
            "entity_type": 3,
            "entity_metadata": {"location": "somewhere"},
        }
    )

    await modify_guild_scheduled_event(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
        name="Launch 2",
        entity_type=GuildScheduledEventEntityType.EXTERNAL,
        channel_id=10,
    )

    assert transport.last == (
        "PATCH",
        "/guilds/2/scheduled-events/1",
        {
            "json": {
                "channel_id": None,
                "name": "Launch 2",
                "entity_type": 3,
            },
            "reason": None,
        },
    )


async def test_delete_guild_scheduled_event() -> None:
    transport = MockTransport(None)

    await delete_guild_scheduled_event(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
    )

    assert transport.last == (
        "DELETE",
        "/guilds/2/scheduled-events/1",
        {},
    )


async def test_get_guild_scheduled_event_users() -> None:
    transport = MockTransport(
        [
            {
                "guild_scheduled_event_id": "1",
                "user": {
                    "id": "3",
                    "username": "alice",
                    "discriminator": "0",
                    "avatar": None,
                },
            }
        ]
    )

    users = await get_guild_scheduled_event_users(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
        limit=50,
        with_member=True,
        before=100,
    )

    assert transport.last == (
        "GET",
        "/guilds/2/scheduled-events/1/users",
        {"params": {"limit": 50, "with_member": True, "before": 100}},
    )
    assert len(users) == 1
    assert users[0].guild_scheduled_event_id == Snowflake(1)
    assert users[0].user.id == Snowflake(3)
    assert users[0].user.username == "alice"
