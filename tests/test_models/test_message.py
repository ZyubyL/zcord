import pytest

from zcord.enums import AllowedMentionType, MessageReferenceType
from zcord.missing import MISSING
from zcord.models import (
    AllowedMentions,
    AttachmentRequest,
    Emoji,
    Message,
    MessageReference,
    ReactionCountDetails,
    SearchAuthor,
    SearchHas,
    SharedClientTheme,
    User,
)
from zcord.snowflake import Snowflake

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
    "colors": ["123456", "ABCDEF", "1E1E2E", "11111B", "123ABC"],
    "gradient_angle": 180,
    "base_mix": 100,
    "base_theme": 1,
}


def test_shared_client_theme_serilization():
    d = SharedClientTheme._from_payload(SHARED_CLIENT_THEME)

    assert d._to_payload() == SHARED_CLIENT_THEME


ALLOWED_MENTIONS = {
    "parse": ["users", "roles", "everyone"],
    "replied_user": False,
}


def test_allowed_mentions_serialization():
    d = AllowedMentions._from_payload(ALLOWED_MENTIONS)

    assert d.parse == (
        AllowedMentionType.USER_MENTIONS,
        AllowedMentionType.ROLE_MENTIONS,
        AllowedMentionType.EVERYONE_MENTIONS,
    )
    assert d._to_payload() == ALLOWED_MENTIONS


def test_allowed_mentions_validation():
    with pytest.raises(ValueError, match="mutually exclusive"):
        AllowedMentions(
            parse=(AllowedMentionType.USER_MENTIONS,),
            users=(Snowflake(1),),
        )._to_payload()

    with pytest.raises(ValueError, match="at most 100"):
        AllowedMentions(
            users=tuple(Snowflake(i) for i in range(101))
        )._to_payload()


def test_attachment_request_serialization():
    upload = AttachmentRequest(id=0, filename="cat.png", description="a cat")
    assert upload._to_payload() == {
        "id": 0,
        "filename": "cat.png",
        "description": "a cat",
    }

    existing = AttachmentRequest._from_payload(
        {"id": "123", "is_spoiler": True}
    )
    assert isinstance(existing.id, Snowflake)
    assert existing._to_payload() == {"id": "123", "is_spoiler": True}


def test_search_author_serialization():
    search_author = SearchAuthor(user=True, bot=False, webhook=MISSING)

    assert search_author.to_params().sort() == ["user", "-bot"].sort()


def test_search_has_serialization():
    search_has = SearchHas(image=True, link=True, embed=False)

    assert search_has.to_params().sort() == ["image", "link", "-embed"].sort()
