from zcord.enums import MessageReferenceType
from zcord.models import (
    Emoji,
    Message,
    MessageReference,
    ReactionCountDetails,
    SharedClientTheme,
    User,
)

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
    d = Message._from_payload(MESSAGE)
    assert isinstance(d.author, User)
    assert isinstance(d.reactions, tuple)
    for reaction in d.reactions:
        assert isinstance(reaction.emoji, Emoji)
        assert isinstance(reaction.count_details, ReactionCountDetails)

    assert d._to_payload() == MESSAGE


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
    d = Message._from_payload(CROSSPOSTED_MESSAGE)
    assert isinstance(d.message_reference, MessageReference)
    assert d.message_reference.type == MessageReferenceType.DEFAULT

    assert d._to_payload() == CROSSPOSTED_MESSAGE


SHARED_CLIENT_THEME = {
    "colors": ["22D71D", "7A9374", "FD2EF6", "C24462", "9B5300"],
    "gradient_angle": 180,
    "base_mix": 100,
    "base_theme": 1,
}


def test_shared_client_theme_serilization():
    d = SharedClientTheme._from_payload(SHARED_CLIENT_THEME)

    assert d._to_payload() == SHARED_CLIENT_THEME
