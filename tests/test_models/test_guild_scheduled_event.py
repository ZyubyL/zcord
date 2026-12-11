from zcord.models import GuildScheduledEvent

SCHEDULED_EVENT = {
    "id": "1059954443799498922",
    "guild_id": "1046920999469330512",
    "name": "Alien meetup",
    "description": "Aliens only!",
    "channel_id": None,
    "creator_id": "787017887877169173",
    "creator": {
        "id": "787017887877169173",
        "username": "dziurwa",
        "avatar": "cff3479a14360e4223f151eb8ad63dec",
        "discriminator": "0",
        "public_flags": 4194560,
        "banner": None,
        "accent_color": None,
        "global_name": "Dziurwa",
        "avatar_decoration_data": None,
        "primary_guild": None,
    },
    "image": "4b07ee3046773e8f2c8be856a70bd1a7",
    "scheduled_start_time": "2023-12-31T23:00:00+00:00",
    "scheduled_end_time": "2024-01-01T23:00:00+00:00",
    "status": 1,
    "entity_type": 3,
    "entity_id": None,
    "recurrence_rule": None,
    "user_count": 7,
    "privacy_level": 2,
    "sku_ids": [],
    "guild_scheduled_event_exceptions": [],
    "entity_metadata": {"location": "somwhere in ocean"},
}


def test_guild_scheduled_event_serialization():
    serialized = GuildScheduledEvent._from_payload(SCHEDULED_EVENT)

    deserialized = serialized._to_payload()
    assert deserialized == SCHEDULED_EVENT
