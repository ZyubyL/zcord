from zcord.enums import ChannelType
from zcord.models import (
    Channel,
    DefaultReaction,
    ForumTag,
    ThreadMetadata,
)

GUILD_CATEGORY_CHANNEL = {
    "id": "1050316092159053876",
    "type": 4,
    "flags": 0,
    "guild_id": "1050316091638952010",
    "name": "\U0001faea",
    "parent_id": None,
    "position": 0,
    "permission_overwrites": [],
}


def test_category_channel_serialization():
    serialized = Channel._from_payload(GUILD_CATEGORY_CHANNEL)
    assert serialized.type == ChannelType.GUILD_CATEGORY

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_CATEGORY_CHANNEL


GUILD_TEXT_CHANNEL = {
    "id": "41771983423143937",
    "guild_id": "41771983423143937",
    "name": "general",
    "type": 0,
    "position": 6,
    "flags": 0,
    "permission_overwrites": [],
    "rate_limit_per_user": 2,
    "nsfw": True,
    "topic": "24/7 chat about how to gank Mike #2",
    "last_message_id": "155117677105512449",
    "parent_id": "399942396007890945",
    "last_pin_timestamp": "2023-02-17T09:22:28+00:00",
    "default_auto_archive_duration": 10080,
    "default_thread_rate_limit_per_user": 0,
}


def test_guild_text_channel_serialization():
    serialized = Channel._from_payload(GUILD_TEXT_CHANNEL)
    assert serialized.type == ChannelType.GUILD_TEXT

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_TEXT_CHANNEL


GUILD_ANNOUCEMENT_CHANNEL = {
    "id": "41771983423143937",
    "guild_id": "41771983423143937",
    "name": "important-news",
    "type": 5,
    "position": 6,
    "flags": 0,
    "permission_overwrites": [],
    "nsfw": True,
    "topic": "Rumors about Half Life 3",
    "last_message_id": "155117677105512449",
    "parent_id": "399942396007890945",
    "last_pin_timestamp": "2023-02-17T09:22:28+00:00",
    "default_auto_archive_duration": 10080,
    "default_thread_rate_limit_per_user": 0,
}


def test_guild_news_channel_serialization():
    serialized = Channel._from_payload(GUILD_ANNOUCEMENT_CHANNEL)
    assert serialized.type == ChannelType.GUILD_ANNOUNCEMENT

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_ANNOUCEMENT_CHANNEL


GUILD_VOICE_CHANNEL = {
    "id": "155101607195836416",
    "last_message_id": "174629835082649376",
    "type": 2,
    "name": "ROCKET CHEESE",
    "position": 5,
    "flags": 0,
    "parent_id": None,
    "bitrate": 96000,
    "user_limit": 0,
    "rtc_region": None,
    "guild_id": "41771983423143937",
    "permission_overwrites": [],
    "rate_limit_per_user": 0,
    "nsfw": False,
}


def test_guild_voice_channel_serialization():
    serialized = Channel._from_payload(GUILD_VOICE_CHANNEL)
    assert serialized.type == ChannelType.GUILD_VOICE

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_VOICE_CHANNEL


GUILD_STAGE_CHANNEL = {
    "id": "1053657210082836620",
    "last_message_id": "1075473541174136834",
    "type": 13,
    "name": "EVENTS",
    "position": 2,
    "flags": 0,
    "parent_id": None,
    "topic": "",
    "bitrate": 64000,
    "user_limit": 10000,
    "rtc_region": None,
    "guild_id": "41771983423143937",
    "permission_overwrites": [],
    "rate_limit_per_user": 0,
    "nsfw": False,
}


def test_guild_stage_channel_serialization():
    serialized = Channel._from_payload(GUILD_STAGE_CHANNEL)
    assert serialized.type == ChannelType.GUILD_STAGE_VOICE

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_STAGE_CHANNEL


GUILD_FORUM_CHANNEL = {
    "id": "1074357242700247173",
    "last_message_id": "1075957063890509894",
    "type": 15,
    "name": "bug-reports",
    "position": 11,
    "flags": 16,
    "parent_id": "399942396007890945",
    "topic": "",
    "guild_id": "41771983423143937",
    "permission_overwrites": [],
    "rate_limit_per_user": 0,
    "nsfw": False,
    "available_tags": [
        {
            "id": "1076275719316983899",
            "name": "Alien",
            "emoji_id": None,
            "emoji_name": "👽",
            "moderated": None,
        }
    ],
    "default_reaction_emoji": {
        "emoji_id": "1066765913208139796",
        "emoji_name": None,
    },
    "default_auto_archive_duration": 10080,
    "default_thread_rate_limit_per_user": 0,
    "default_sort_order": None,
    "default_forum_layout": 0,
}


def test_guild_forum_serialization():
    serialized = Channel._from_payload(GUILD_FORUM_CHANNEL)
    assert serialized.type == ChannelType.GUILD_FORUM
    assert isinstance(serialized.available_tags, tuple)
    for tag in serialized.available_tags:
        assert isinstance(tag, ForumTag)
    assert isinstance(serialized.default_reaction_emoji, DefaultReaction)

    deserialized = serialized._to_payload()
    assert deserialized == GUILD_FORUM_CHANNEL


DM_CHANNEL = {
    "last_message_id": "3343820033257021450",
    "type": 1,
    "id": "319674150115610528",
    "flags": 0,
    "recipients": [
        {
            "id": "728342296696979526",
            "username": "splatter",
            "avatar": "40ab813a6e1b6170dc4e7d1f2331bfeb",
            "discriminator": "0",
            "public_flags": 4194304,
            "banner": "a_999640fa66eb908d8ec2f969516b97c8",
            "accent_color": 11983775,
            "global_name": "not splatter",
            "avatar_decoration_data": None,
            "primary_guild": None,
        }
    ],
}


def test_dm_channel_serialization():
    serialized = Channel._from_payload(DM_CHANNEL)
    assert serialized.type == ChannelType.DM
    # assert isinstance(serialized.recipients, tuple)
    # for user in serialized.recipients:
    #     assert isinstance(user, User)

    deserialized = serialized._to_payload()
    assert deserialized == DM_CHANNEL


GDM_CHANNEL = {
    "name": "Some test channel",
    "icon": None,
    "recipients": [
        {
            "id": "728342296696979526",
            "username": "splatter",
            "avatar": "40ab813a6e1b6170dc4e7d1f2331bfeb",
            "discriminator": "0",
            "public_flags": 4194304,
            "banner": "a_999640fa66eb908d8ec2f969516b97c8",
            "accent_color": 11983775,
            "global_name": "not splatter",
            "avatar_decoration_data": None,
            "primary_guild": None,
        },
        {
            "id": "211270674482724864",
            "username": "11pixels",
            "avatar": "40e250de9c74346c480e7e16da242b47",
            "discriminator": "0",
            "public_flags": 4194880,
            "banner": "785814ab5375e10deafe9e7de256dd0e",
            "accent_color": 47615,
            "global_name": "12pixels",
            "avatar_decoration_data": None,
            "primary_guild": None,
        },
    ],
    "last_message_id": "3343820033257021450",
    "type": 3,
    "id": "319674150115710528",
    "flags": 0,
    "owner_id": "82198810841029460",
}


def test_gdm_channel_serialization():
    serialized = Channel._from_payload(GDM_CHANNEL)
    assert serialized.type == ChannelType.GROUP_DM
    # assert isinstance(serialized.recipients, tuple)
    # for user in serialized.recipients:
    #     assert isinstance(user, User)

    deserialized = serialized._to_payload()
    assert deserialized == GDM_CHANNEL


THREAD = {
    "id": "41771983423143937",
    "guild_id": "41771983423143937",
    "parent_id": "41771983423143937",
    "owner_id": "41771983423143937",
    "name": "don't buy dota-2",
    "type": 11,
    "last_message_id": "155117677105512449",
    "message_count": 1,
    "member_count": 5,
    "rate_limit_per_user": 2,
    "thread_metadata": {
        "archived": False,
        "auto_archive_duration": 1440,
        "archive_timestamp": "2021-04-12T23:40:39.855793+00:00",
        "locked": False,
    },
    "total_message_sent": 1,
    "applied_tags": [],
}


def test_thread_serialization():
    serialized = Channel._from_payload(THREAD)
    assert serialized.type == ChannelType.PUBLIC_THREAD
    assert isinstance(serialized.thread_metadata, ThreadMetadata)

    deserialized = serialized._to_payload()
    assert deserialized == THREAD
