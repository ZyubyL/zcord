from datetime import datetime

import pytest

from zcord.bitfields import GuildMemberFlag, Permission
from zcord.enums import ChannelType, OnboardingMode, WidgetStyle
from zcord.http.rest import (
    add_guild_member,
    add_guild_member_role,
    begin_guild_prune,
    bulk_guild_ban,
    create_guild_ban,
    create_guild_channel,
    create_guild_role,
    delete_guild_integration,
    delete_guild_role,
    get_guild,
    get_guild_ban,
    get_guild_bans,
    get_guild_channels,
    get_guild_integrations,
    get_guild_invites,
    get_guild_member,
    get_guild_member_permissions,
    get_guild_onboarding,
    get_guild_preview,
    get_guild_prune_count,
    get_guild_role,
    get_guild_role_member_counts,
    get_guild_role_permissions,
    get_guild_roles,
    get_guild_vanity_url,
    get_guild_voice_regions,
    get_guild_welcome_screen,
    get_guild_widget,
    get_guild_widget_image,
    get_guild_widget_settings,
    list_active_guild_threads,
    list_guild_members,
    modify_current_member,
    modify_guild,
    modify_guild_channel_positions,
    modify_guild_incident_actions,
    modify_guild_member,
    modify_guild_onboarding,
    modify_guild_role,
    modify_guild_role_positions,
    modify_guild_welcome_screen,
    modify_guild_widget,
    remove_guild_ban,
    remove_guild_member,
    remove_guild_member_role,
    search_guild_members,
)
from zcord.missing import MISSING
from zcord.models.channel import ChannelPosition
from zcord.models.guild import WelcomeScreenChannel
from zcord.models.role import RolePosition
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

GUILD_PAYLOAD = {
    "id": "197038439483310086",
    "name": "Discord Testers",
    "icon": "f64c482b807da4f539cff778d174971c",
    "description": "The official place to report Discord Bugs!",
    "splash": None,
    "discovery_splash": None,
    "features": [
        "ANIMATED_ICON",
        "VERIFIED",
        "NEWS",
        "VANITY_URL",
        "DISCOVERABLE",
        "MORE_EMOJI",
        "INVITE_SPLASH",
        "BANNER",
        "COMMUNITY",
    ],
    "emojis": [],
    "banner": "9b6439a7de04f1d26af92f84ac9e1e4a",
    "owner_id": "73193882359173120",
    "application_id": None,
    "region": None,
    "afk_channel_id": None,
    "afk_timeout": 300,
    "system_channel_id": None,
    "widget_enabled": True,
    "widget_channel_id": None,
    "verification_level": 3,
    "roles": [],
    "default_message_notifications": 1,
    "mfa_level": 1,
    "explicit_content_filter": 2,
    "max_presences": 40000,
    "max_members": 250000,
    "vanity_url_code": "discord-testers",
    "premium_tier": 3,
    "premium_subscription_count": 33,
    "system_channel_flags": 0,
    "preferred_locale": "en-US",
    "rules_channel_id": "441688182833020939",
    "public_updates_channel_id": "281283303326089216",
    "safety_alerts_channel_id": "281283303326089216",
}

GUILD_PREVIEW_PAYLOAD = {
    "id": "197038439483310086",
    "name": "Discord Testers",
    "icon": "f64c482b807da4f539cff778d174971c",
    "splash": None,
    "discovery_splash": None,
    "emojis": [],
    "features": [
        "DISCOVERABLE",
        "VANITY_URL",
        "ANIMATED_ICON",
        "INVITE_SPLASH",
        "NEWS",
        "COMMUNITY",
        "BANNER",
        "VERIFIED",
        "MORE_EMOJI",
    ],
    "approximate_member_count": 60814,
    "approximate_presence_count": 20034,
    "description": "The official place to report Discord Bugs!",
    "stickers": [],
}


async def test_get_guild() -> None:
    transport = MockTransport(GUILD_PAYLOAD)

    guild = await get_guild(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        with_count=True,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086",
        {"params": {"with_count": True}},
    )
    assert guild.id == Snowflake(197038439483310086)
    assert guild.name == "Discord Testers"


async def test_get_guild_preview() -> None:
    transport = MockTransport(GUILD_PREVIEW_PAYLOAD)

    preview = await get_guild_preview(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == ("GET", "/guilds/197038439483310086/preview", {})
    assert preview.id == Snowflake(197038439483310086)
    assert preview.approximate_member_count == 60814


async def test_modify_guild() -> None:
    transport = MockTransport(GUILD_PAYLOAD)

    guild = await modify_guild(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        name="Discord Testers",
        description="hello",
        reason="update",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086",
        {
            "json": {"name": "Discord Testers", "description": "hello"},
            "reason": "update",
        },
    )
    assert guild.id == Snowflake(197038439483310086)


async def test_modify_guild_requires_field() -> None:
    transport = MockTransport(GUILD_PAYLOAD)

    with pytest.raises(ValueError, match="at least one keyword argument"):
        await modify_guild(transport, 197038439483310086)  # ty: ignore[invalid-argument-type]


async def test_get_guild_channels() -> None:
    channel_payload = {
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
    }
    transport = MockTransport([channel_payload])

    channels = await get_guild_channels(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == ("GET", "/guilds/197038439483310086/channels", {})
    assert len(channels) == 1
    assert channels[0].id == Snowflake(41771983423143937)
    assert channels[0].name == "general"


async def test_create_guild_channel() -> None:
    channel_payload = {
        "id": "41771983423143937",
        "guild_id": "197038439483310086",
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
    }
    transport = MockTransport(channel_payload)

    channel = await create_guild_channel(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        name="general",
        type=ChannelType.GUILD_TEXT,
        topic="24/7 chat about how to gank Mike #2",
        reason="setup",
    )

    assert transport.last == (
        "POST",
        "/guilds/197038439483310086/channels",
        {
            "json": {
                "name": "general",
                "type": 0,
                "topic": "24/7 chat about how to gank Mike #2",
            },
            "reason": "setup",
        },
    )
    assert channel.id == Snowflake(41771983423143937)
    assert channel.name == "general"


async def test_modify_guild_channel_positions() -> None:
    transport = MockTransport(None)

    await modify_guild_channel_positions(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        positions=[
            ChannelPosition(id=Snowflake(41771983423143937), position=0),
            ChannelPosition(
                id=Snowflake(41771983423143938),
                parent_id=Snowflake(399942396007890945),
                lock_permissions=True,
            ),
        ],
        reason="reorder",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/channels",
        {
            "json": [
                {"id": "41771983423143937", "position": 0},
                {
                    "id": "41771983423143938",
                    "lock_permissions": True,
                    "parent_id": "399942396007890945",
                },
            ],
            "reason": "reorder",
        },
    )


async def test_list_active_guild_threads() -> None:
    payload = {
        "threads": [
            {
                "id": "41771983423143937",
                "guild_id": "41771983423143937",
                "parent_id": "41771983423143936",
                "name": "test thread",
                "type": 11,
                "owner_id": "41771983423143932",
                "thread_metadata": {
                    "archived": False,
                    "archive_timestamp": "2021-04-12T23:40:39.855793+00:00",
                    "auto_archive_duration": 1440,
                    "locked": False,
                },
                "message_count": 1,
                "member_count": 1,
            }
        ],
        "members": [
            {"id": "41771983423143937", "user_id": "41771983423143932"}
        ],
    }
    transport = MockTransport(payload)

    page = await list_active_guild_threads(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
    )

    assert transport.last == (
        "GET",
        "/guilds/41771983423143937/threads/active",
        {"params": MISSING},
    )
    assert page.has_more is MISSING
    assert page.threads[0].name == "test thread"
    assert page.members[0].user_id == Snowflake(41771983423143932)


async def test_get_guild_member() -> None:
    member_payload = {
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 0,
    }
    transport = MockTransport(member_payload)

    member = await get_guild_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/members/80351110224678912",
        {},
    )
    assert member.nick == "Nelly"
    assert member.user is not MISSING
    assert member.user.id == Snowflake(80351110224678912)


async def test_list_guild_members() -> None:
    member_payload = {
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 0,
    }
    transport = MockTransport([member_payload])

    members = await list_guild_members(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        limit=10,
        after=80351110224678912,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/members",
        {"params": {"limit": 10, "after": 80351110224678912}},
    )
    assert len(members) == 1
    assert members[0].user is not MISSING
    assert members[0].user.id == Snowflake(80351110224678912)


async def test_list_guild_members_validates_limit() -> None:
    transport = MockTransport([])

    with pytest.raises(ValueError, match="limit"):
        await list_guild_members(
            transport,  # ty: ignore[invalid-argument-type]
            197038439483310086,
            limit=0,
        )


async def test_search_guild_members() -> None:
    member_payload = {
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 0,
    }
    transport = MockTransport([member_payload])

    members = await search_guild_members(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        query="Nel",
        limit=10,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/members/search",
        {"params": {"query": "Nel", "limit": 10}},
    )
    assert len(members) == 1
    assert members[0].user is not MISSING
    assert members[0].user.id == Snowflake(80351110224678912)


async def test_search_guild_members_validates_limit() -> None:
    transport = MockTransport([])

    with pytest.raises(ValueError, match="limit"):
        await search_guild_members(
            transport,  # ty: ignore[invalid-argument-type]
            197038439483310086,
            query="Nel",
            limit=0,
        )


async def test_get_guild_member_permissions() -> None:
    transport = MockTransport({"permissions": "2147483648"})

    permissions = await get_guild_member_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/permissions/member/80351110224678912",
        {},
    )
    assert permissions == Permission(2147483648)


async def test_add_guild_member() -> None:
    member_payload = {
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 0,
    }
    transport = MockTransport(member_payload)

    member = await add_guild_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        access_token="token",
        nick="Nelly",
    )

    assert transport.last == (
        "PUT",
        "/guilds/197038439483310086/members/80351110224678912",
        {"json": {"access_token": "token", "nick": "Nelly"}},
    )
    assert member is not None
    assert member.user is not MISSING
    assert member.user.id == Snowflake(80351110224678912)


async def test_add_guild_member_already_joined() -> None:
    transport = MockTransport(None)

    member = await add_guild_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        access_token="token",
    )

    assert member is None


async def test_modify_guild_member() -> None:
    member_payload = {
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 4,
    }
    transport = MockTransport(member_payload)

    member = await modify_guild_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        nick="Nelly",
        flags=GuildMemberFlag.BYPASSES_VERIFICATION,
        reason="verify",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/members/80351110224678912",
        {
            "json": {"nick": "Nelly", "flags": 4},
            "reason": "verify",
        },
    )
    assert member.nick == "Nelly"
    assert member.flags == GuildMemberFlag.BYPASSES_VERIFICATION


async def test_modify_current_member() -> None:
    member_payload = {
        "nick": "Nelly",
        "roles": [],
        "joined_at": "2015-04-26T06:26:56.936000+00:00",
        "deaf": False,
        "mute": False,
        "flags": 0,
    }
    transport = MockTransport(member_payload)

    member = await modify_current_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        nick="Nelly",
        bio="hi",
        reason="profile",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/members/@me",
        {"json": {"nick": "Nelly", "bio": "hi"}, "reason": "profile"},
    )
    assert member.nick == "Nelly"


async def test_add_guild_member_role() -> None:
    transport = MockTransport(None)

    await add_guild_member_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        123456789012345678,
        reason="assign",
    )

    assert transport.last == (
        "PUT",
        "/guilds/197038439483310086/members/80351110224678912/roles/123456789012345678",
        {"reason": "assign"},
    )


async def test_remove_guild_member_role() -> None:
    transport = MockTransport(None)

    await remove_guild_member_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        123456789012345678,
        reason="cleanup",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/197038439483310086/members/80351110224678912/roles/123456789012345678",
        {"reason": "cleanup"},
    )


async def test_remove_guild_member() -> None:
    transport = MockTransport(None)

    await remove_guild_member(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        reason="kick",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/197038439483310086/members/80351110224678912",
        {"reason": "kick"},
    )


async def test_get_guild_bans() -> None:
    ban_payload = {
        "reason": "spam",
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
    }
    transport = MockTransport([ban_payload])

    bans = await get_guild_bans(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        limit=10,
        after=80351110224678912,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/bans",
        {"params": {"limit": 10, "after": 80351110224678912}},
    )
    assert len(bans) == 1
    assert bans[0].reason == "spam"
    assert bans[0].user.id == Snowflake(80351110224678912)


async def test_get_guild_ban() -> None:
    ban_payload = {
        "reason": "spam",
        "user": {
            "id": "80351110224678912",
            "username": "Nelly",
            "discriminator": "1337",
            "avatar": "8342729096ea3675442027381ff50dfe",
        },
    }
    transport = MockTransport(ban_payload)

    ban = await get_guild_ban(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/bans/80351110224678912",
        {},
    )
    assert ban.reason == "spam"
    assert ban.user.id == Snowflake(80351110224678912)


async def test_create_guild_ban() -> None:
    transport = MockTransport(None)

    await create_guild_ban(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        delete_message_seconds=3600,
        reason="spam",
    )

    assert transport.last == (
        "PUT",
        "/guilds/197038439483310086/bans/80351110224678912",
        {"json": {"delete_message_seconds": 3600}, "reason": "spam"},
    )


async def test_create_guild_ban_deprecated_days_warns() -> None:
    transport = MockTransport(None)

    with pytest.warns(UserWarning, match="delete_message_days"):
        await create_guild_ban(
            transport,  # ty: ignore[invalid-argument-type]
            197038439483310086,
            80351110224678912,
            delete_message_days=1,
        )

    assert transport.last[2]["json"] == {"delete_message_days": 1}


async def test_create_guild_ban_validates() -> None:
    transport = MockTransport(None)

    with pytest.raises(ValueError, match="delete_message_seconds"):
        await create_guild_ban(
            transport,  # ty: ignore[invalid-argument-type]
            197038439483310086,
            80351110224678912,
            delete_message_seconds=700000,
        )


async def test_remove_guild_ban() -> None:
    transport = MockTransport(None)

    await remove_guild_ban(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        80351110224678912,
        reason="appeal",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/197038439483310086/bans/80351110224678912",
        {"reason": "appeal"},
    )


async def test_bulk_guild_ban() -> None:
    transport = MockTransport(
        {"banned_users": ["80351110224678912"], "failed_users": []}
    )

    result = await bulk_guild_ban(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        user_ids=[80351110224678912],
        delete_message_seconds=3600,
        reason="raid",
    )

    assert transport.last == (
        "POST",
        "/guilds/197038439483310086/bulk-ban",
        {
            "json": {
                "user_ids": [80351110224678912],
                "delete_message_seconds": 3600,
            },
            "reason": "raid",
        },
    )
    assert result.banned_users == (Snowflake(80351110224678912),)
    assert result.failed_users == ()


async def test_bulk_guild_ban_validates() -> None:
    transport = MockTransport(None)

    with pytest.raises(ValueError, match="200 users"):
        await bulk_guild_ban(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            user_ids=list(range(201)),
        )

    with pytest.raises(ValueError, match="delete_message_seconds"):
        await bulk_guild_ban(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            user_ids=[1],
            delete_message_seconds=700000,
        )


ROLE_PAYLOAD = {
    "id": "41771983423143936",
    "name": "WE DEM BOYZZ!!!!!!",
    "color": 3447003,
    "hoist": True,
    "icon": "cf3ced8600b777c9486c6d8d84fb4327",
    "unicode_emoji": None,
    "position": 1,
    "permissions": "66321471",
    "managed": False,
    "mentionable": False,
}


async def test_get_guild_roles() -> None:
    transport = MockTransport([ROLE_PAYLOAD])

    roles = await get_guild_roles(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == ("GET", "/guilds/197038439483310086/roles", {})
    assert len(roles) == 1
    assert roles[0].id == Snowflake(41771983423143936)
    assert roles[0].name == "WE DEM BOYZZ!!!!!!"


async def test_get_guild_role() -> None:
    transport = MockTransport(ROLE_PAYLOAD)

    role = await get_guild_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        41771983423143936,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/roles/41771983423143936",
        {},
    )
    assert role.id == Snowflake(41771983423143936)
    assert role.hoist is True


async def test_get_guild_role_permissions() -> None:
    transport = MockTransport({"permissions": "2147483648"})

    permissions = await get_guild_role_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        41771983423143936,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/permissions/role/41771983423143936",
        {},
    )
    assert permissions == Permission(2147483648)


async def test_get_guild_role_member_counts() -> None:
    transport = MockTransport({"41771983423143936": 10, "41771983423143937": 3})

    counts = await get_guild_role_member_counts(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/roles/member-counts",
        {},
    )
    assert counts == {
        Snowflake(41771983423143936): 10,
        Snowflake(41771983423143937): 3,
    }


async def test_create_guild_role() -> None:
    transport = MockTransport(ROLE_PAYLOAD)

    role = await create_guild_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        name="new role",
        permissions=66321471,
        hoist=True,
        mentionable=False,
        reason="setup",
    )

    assert transport.last == (
        "POST",
        "/guilds/197038439483310086/roles",
        {
            "json": {
                "name": "new role",
                "permissions": 66321471,
                "hoist": True,
                "mentionable": False,
            },
            "reason": "setup",
        },
    )
    assert role.id == Snowflake(41771983423143936)


async def test_create_guild_role_validates_name() -> None:
    transport = MockTransport(ROLE_PAYLOAD)

    with pytest.raises(ValueError, match="name"):
        await create_guild_role(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            name="",
        )


async def test_modify_guild_role_positions() -> None:
    transport = MockTransport([ROLE_PAYLOAD])

    roles = await modify_guild_role_positions(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        [RolePosition(id=Snowflake(41771983423143936), position=2)],
        reason="reorder",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/roles",
        {
            "json": [{"id": "41771983423143936", "position": 2}],
            "reason": "reorder",
        },
    )
    assert len(roles) == 1
    assert roles[0].id == Snowflake(41771983423143936)


async def test_modify_guild_role() -> None:
    transport = MockTransport(ROLE_PAYLOAD)

    role = await modify_guild_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        41771983423143936,
        name="new name",
        hoist=False,
        mentionable=True,
        reason="rename",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/roles/41771983423143936",
        {
            "json": {
                "name": "new name",
                "hoist": False,
                "mentionable": True,
            },
            "reason": "rename",
        },
    )
    assert role.id == Snowflake(41771983423143936)


async def test_modify_guild_role_validates_name() -> None:
    transport = MockTransport(ROLE_PAYLOAD)

    with pytest.raises(ValueError, match="name"):
        await modify_guild_role(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            2,
            name="",
        )


async def test_delete_guild_role() -> None:
    transport = MockTransport(None)

    await delete_guild_role(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        41771983423143936,
        reason="cleanup",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/197038439483310086/roles/41771983423143936",
        {"reason": "cleanup"},
    )


async def test_get_guild_prune_count() -> None:
    transport = MockTransport({"pruned": 2})

    count = await get_guild_prune_count(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        days=7,
        include_roles=[123, 456],
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/prune",
        {"params": {"days": 7, "include_roles": "123,456"}},
    )
    assert count == 2


async def test_get_guild_prune_count_validates_days() -> None:
    transport = MockTransport({"pruned": 0})

    with pytest.raises(ValueError, match="days"):
        await get_guild_prune_count(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            days=0,
        )


async def test_begin_guild_prune() -> None:
    transport = MockTransport({"pruned": 2})

    pruned = await begin_guild_prune(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        days=7,
        compute_prune_count=True,
        include_roles=[123, 456],
        reason="cleanup",
    )

    assert transport.last == (
        "POST",
        "/guilds/197038439483310086/prune",
        {
            "json": {
                "days": 7,
                "compute_prune_count": True,
                "include_roles": [123, 456],
            },
            "reason": "cleanup",
        },
    )
    assert pruned == 2


async def test_begin_guild_prune_validates_days() -> None:
    transport = MockTransport({"pruned": 0})

    with pytest.raises(ValueError, match="days"):
        await begin_guild_prune(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            days=0,
        )


async def test_get_guild_voice_regions() -> None:
    transport = MockTransport(
        [
            {
                "id": "us-west",
                "name": "US West",
                "optimal": True,
                "deprecated": False,
                "custom": False,
            }
        ]
    )

    regions = await get_guild_voice_regions(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/regions",
        {},
    )
    assert len(regions) == 1
    assert regions[0].id == "us-west"
    assert regions[0].optimal is True


async def test_get_guild_invites() -> None:
    transport = MockTransport(
        [
            {
                "type": 0,
                "code": "0vCdhLbwjZZTWZLD",
                "channel": None,
                "guild": None,
                "expires_at": None,
                "flags": 0,
            }
        ]
    )

    invites = await get_guild_invites(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == ("GET", "/guilds/197038439483310086/invites", {})
    assert len(invites) == 1
    assert invites[0].code == "0vCdhLbwjZZTWZLD"


async def test_get_guild_integrations() -> None:
    transport = MockTransport(
        [
            {
                "id": "123456789012345678",
                "name": "Twitch",
                "type": "twitch",
                "account": {"id": "123", "name": "twitchuser"},
            }
        ]
    )

    integrations = await get_guild_integrations(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/integrations",
        {},
    )
    assert len(integrations) == 1
    assert integrations[0].id == Snowflake(123456789012345678)
    assert integrations[0].name == "Twitch"


async def test_delete_guild_integration() -> None:
    transport = MockTransport(None)

    await delete_guild_integration(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        123456789012345678,
        reason="cleanup",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/197038439483310086/integrations/123456789012345678",
        {"reason": "cleanup"},
    )


async def test_get_guild_widget_settings() -> None:
    transport = MockTransport(
        {"enabled": False, "channel_id": "41771983423143937"}
    )

    settings = await get_guild_widget_settings(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/widget",
        {},
    )
    assert settings.enabled is False
    assert settings.channel_id == Snowflake(41771983423143937)


async def test_modify_guild_widget() -> None:
    transport = MockTransport(
        {"enabled": False, "channel_id": "41771983423143937"}
    )

    settings = await modify_guild_widget(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        enabled=False,
        channel_id=41771983423143937,
        reason="cleanup",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/widget",
        {
            "json": {"enabled": False, "channel_id": 41771983423143937},
            "reason": "cleanup",
        },
    )
    assert settings.enabled is False
    assert settings.channel_id == Snowflake(41771983423143937)


async def test_get_guild_widget() -> None:
    transport = MockTransport(
        {
            "id": "2909267986263572999",
            "name": "Test Server",
            "instant_invite": "https://discord.com/invite/discord-devs",
            "channels": [],
            "members": [],
            "presence_count": 1,
        }
    )

    widget = await get_guild_widget(
        transport,  # ty: ignore[invalid-argument-type]
        2909267986263572999,
    )

    assert transport.last == (
        "GET",
        "/guilds/2909267986263572999/widget.json",
        {},
    )
    assert widget.id == Snowflake(2909267986263572999)
    assert widget.name == "Test Server"
    assert widget.presence_count == 1


async def test_get_guild_vanity_url() -> None:
    transport = MockTransport(
        {
            "type": 0,
            "code": "discord-testers",
            "channel": None,
            "guild": None,
            "expires_at": None,
            "flags": 0,
        }
    )

    invite = await get_guild_vanity_url(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/vanity-url",
        {},
    )
    assert invite.code == "discord-testers"


async def test_get_guild_widget_image() -> None:
    transport = MockTransport(b"\x89PNG\r\n\x1a\n")

    image = await get_guild_widget_image(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        style=WidgetStyle.SHIELD,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/widget.png",
        {"params": {"style": "shield"}, "raw": True},
    )
    assert image == b"\x89PNG\r\n\x1a\n"


async def test_get_guild_welcome_screen() -> None:
    transport = MockTransport(
        {
            "description": "Discord API, bots, and SDKs.",
            "welcome_channels": [
                {
                    "channel_id": "697138785317814292",
                    "description": "Follow for updates",
                    "emoji_id": None,
                    "emoji_name": "📡",
                }
            ],
        }
    )

    screen = await get_guild_welcome_screen(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
    )

    assert transport.last == (
        "GET",
        "/guilds/197038439483310086/welcome-screen",
        {},
    )
    assert screen.description is not None
    assert screen.welcome_channels[0].channel_id == Snowflake(
        697138785317814292
    )


async def test_modify_guild_welcome_screen() -> None:
    transport = MockTransport(
        {
            "description": "Discord API, bots, and SDKs.",
            "welcome_channels": [
                {
                    "channel_id": "697138785317814292",
                    "description": "Follow for updates",
                    "emoji_id": None,
                    "emoji_name": "📡",
                }
            ],
        }
    )

    screen = await modify_guild_welcome_screen(
        transport,  # ty: ignore[invalid-argument-type]
        197038439483310086,
        enabled=True,
        description="Discord API, bots, and SDKs.",
        welcome_channels=[
            WelcomeScreenChannel(
                channel_id=Snowflake(697138785317814292),
                description="Follow for updates",
                emoji_id=None,
                emoji_name="📡",
            )
        ],
        reason="setup",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/197038439483310086/welcome-screen",
        {
            "json": {
                "enabled": True,
                "welcome_channels": [
                    {
                        "channel_id": "697138785317814292",
                        "description": "Follow for updates",
                        "emoji_id": None,
                        "emoji_name": "📡",
                    }
                ],
                "description": "Discord API, bots, and SDKs.",
            },
            "reason": "setup",
        },
    )
    assert screen.welcome_channels[0].channel_id == Snowflake(
        697138785317814292
    )


async def test_get_guild_onboarding():
    onboarding = {
        "guild_id": "960007075288915998",
        "prompts": [],
        "default_channel_ids": ["960007075288916001"],
        "enabled": True,
        "mode": 0,
    }
    transport = MockTransport(onboarding)
    result = await get_guild_onboarding(
        transport,  # ty: ignore[invalid-argument-type]
        960007075288915998,
    )

    assert transport.last == (
        "GET",
        "/guilds/960007075288915998/onboarding",
        {},
    )
    assert result.guild_id == Snowflake(960007075288915998)
    assert result.enabled is True
    assert result.default_channel_ids == (Snowflake(960007075288916001),)


async def test_modify_guild_onboarding():
    onboarding = {
        "guild_id": "960007075288915998",
        "prompts": [],
        "default_channel_ids": ["960007075288916001"],
        "enabled": True,
        "mode": 1,
    }
    transport = MockTransport(onboarding)
    result = await modify_guild_onboarding(
        transport,  # ty: ignore[invalid-argument-type]
        960007075288915998,
        enabled=True,
        mode=OnboardingMode.ONBOARDING_ADVANCED,
        default_channel_ids=[960007075288916001],
        reason="setup",
    )

    assert transport.last == (
        "PUT",
        "/guilds/960007075288915998/onboarding",
        {
            "json": {
                "default_channel_ids": [960007075288916001],
                "enabled": True,
                "mode": 1,
            },
            "reason": "setup",
        },
    )
    assert result.enabled is True
    assert result.mode == OnboardingMode.ONBOARDING_ADVANCED


async def test_modify_guild_incident_actions():
    transport = MockTransport(
        {
            "invites_disabled_until": "2024-02-15T12:00:00+00:00",
            "dms_disabled_until": None,
        }
    )
    result = await modify_guild_incident_actions(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        invites_disabled_until=datetime.fromisoformat(
            "2024-02-15T12:00:00+00:00"
        ),
    )

    assert transport.last == (
        "PUT",
        "/guilds/123/incident-actions",
        {
            "json": {
                "invites_disabled_until": "2024-02-15T12:00:00+00:00",
            }
        },
    )
    assert result.invites_disabled_until == datetime.fromisoformat(
        "2024-02-15T12:00:00+00:00"
    )
    assert result.dms_disabled_until is None
