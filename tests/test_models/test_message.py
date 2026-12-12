from zcord.enums import MessageReferenceType
from zcord.models import Emoji, Message, MessageReference, ReactionCountDetails

MESSAGE = {
    "id": "1076229630052270231",
    "type": 0,
    "content": "guh",
    "channel_id": "1029316811088478299",
    "author": {
        "id": "545581357812678656",
        "username": "alien",
        "global_name": "Alien",
        "avatar": "60387de43133809b083fb0f7458d2708",
        "avatar_decoration_data": None,
        "discriminator": "0",
        "public_flags": 4194432,
        "primary_guild": None,
    },
    "attachments": [],
    "embeds": [],
    "mentions": [],
    "mention_roles": [],
    "pinned": False,
    "mention_everyone": False,
    "tts": False,
    "timestamp": "2023-02-17T19:52:19.184000+00:00",
    "edited_timestamp": None,
    "flags": 0,
    "components": [],
    "reactions": [
        {
            "emoji": {"id": None, "name": "‼️"},
            "count": 2,
            "count_details": {"burst": 0, "normal": 82},
            "burst_colors": [
                "#f0ca59",
                "#4c704f",
                "#e07f45",
                "#f0ae59",
                "#f0bc59",
                "#f0a059",
                "#e08e45",
                "#f0984a",
            ],
            "me_burst": False,
            "me": False,
        }
    ],
}


def test_message_serialization():
    serialized = Message._from_payload(MESSAGE)
    assert isinstance(serialized.reactions, tuple)
    for reaction in serialized.reactions:
        assert isinstance(reaction.emoji, Emoji)
        assert isinstance(reaction.count_details, ReactionCountDetails)

    deserialized = serialized._to_payload()
    assert deserialized == MESSAGE


CROSSPOSTED_MESSAGE = {
    "id": "1076589465084104805",
    "type": 0,
    "content": "test",
    "channel_id": "909072028911423498",
    "author": {
        "bot": True,
        "id": "999498190359371866",
        "username": "Testing Server #News",
        "avatar": "47b30f67c7e2c15637936cd180dd681c",
        "discriminator": "0000",
    },
    "attachments": [],
    "embeds": [],
    "mentions": [],
    "mention_roles": [],
    "pinned": False,
    "mention_everyone": False,
    "tts": False,
    "timestamp": "2023-02-18T19:42:10.541000+00:00",
    "edited_timestamp": None,
    "flags": 2,
    "components": [],
    "webhook_id": "999498190359371866",
    "message_reference": {
        "type": 0,
        "channel_id": "901900332408381450",
        "guild_id": "901900332408381449",
        "message_id": "1076589456297054320",
    },
}


def test_crossposted_message_serialization():
    serialized = Message._from_payload(CROSSPOSTED_MESSAGE)
    assert isinstance(serialized.message_reference, MessageReference)
    assert serialized.message_reference.type == MessageReferenceType.DEFAULT

    deserialized = serialized._to_payload()
    assert deserialized == CROSSPOSTED_MESSAGE
