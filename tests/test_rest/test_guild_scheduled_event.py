from zcord.http.rest import list_scheduled_events_for_guild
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
