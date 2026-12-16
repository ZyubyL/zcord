from zcord.models import StageInstance

STAGE_INSTANCE = {
    "id": "840647391636226060",
    "guild_id": "197038439483310086",
    "channel_id": "733488538393510049",
    "topic": "Testing Testing, 123",
    "privacy_level": 1,
    "discoverable_disabled": False,
    "guild_scheduled_event_id": "947656305244532806",
}


def test_stage_instance_serialization():
    d = StageInstance._from_payload(STAGE_INSTANCE)

    assert d._to_payload() == STAGE_INSTANCE
