from datetime import UTC, datetime

import pytest

from zcord.bitfields import MessageFlag, Permission
from zcord.enums import ChannelType, OverwriteType
from zcord.http.rest import (
    add_thread_member,
    create_channel_invite,
    delete_channel,
    delete_channel_permissions,
    edit_channel_permissions,
    follow_announcement_channel,
    get_channel,
    get_channel_invite,
    get_channel_member_permissions,
    get_channel_role_permissions,
    get_thread_member,
    group_dm_add_recipient,
    group_dm_remove_recipient,
    join_thread,
    leave_thread,
    list_joined_private_archived_threads,
    list_private_archived_threads,
    list_public_archived_threads,
    list_thread_members,
    modify_channel,
    remove_thread_member,
    set_voice_channel_status,
    start_thread_from_message,
    start_thread_in_forum_or_media_channel,
    start_thread_without_message,
    trigger_typing_indicator,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

TEXT_CHANNEL_PAYLOAD = {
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

INVITE_PAYLOAD = {
    "type": 0,
    "code": "jvuBeT38",
    "expires_at": "2023-07-22T18:30:11+00:00",
    "guild": {
        "id": "1046920999469330512",
        "name": "Alien Network",
        "splash": None,
        "banner": None,
        "description": "Where the aliens are.",
        "icon": "66b0f4d96c145970fa9d96ada8afadf3",
        "features": [],
        "verification_level": 2,
        "vanity_url_code": "alien",
        "nsfw_level": 0,
        "premium_subscription_count": 14,
    },
    "channel": {
        "id": "1057241425793798144",
        "type": 2,
        "name": "alien noises",
    },
    "approximate_member_count": 100,
    "approximate_presence_count": 99,
}


async def test_get_channel() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await get_channel(transport, 41771983423143937)  # ty: ignore[invalid-argument-type]

    assert transport.last == ("GET", "/channels/41771983423143937", {})
    assert channel.id == Snowflake(41771983423143937)
    assert channel.name == "general"
    assert channel.type == ChannelType.GUILD_TEXT


async def test_modify_channel() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await modify_channel(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        ChannelType.GUILD_TEXT,
        name="general-chat",
        topic="new topic",
        bitrate=64000,  # not allowed for text channels, should be omitted
        reason="cleanup",
    )

    assert transport.last == (
        "PATCH",
        "/channels/41771983423143937",
        {
            "json": {"name": "general-chat", "topic": "new topic"},
            "reason": "cleanup",
        },
    )
    assert channel.id == Snowflake(41771983423143937)


async def test_modify_channel_validates_input() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    with pytest.raises(ValueError, match="name"):
        await modify_channel(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            ChannelType.GUILD_TEXT,
            name="",
        )

    with pytest.raises(ValueError, match="GUILD_TEXT channel can only"):
        await modify_channel(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            ChannelType.GUILD_TEXT,
            type=ChannelType.GUILD_TEXT,
        )

    with pytest.raises(TypeError, match="cannot modify channel type"):
        await modify_channel(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            ChannelType.DM,
            name="x",
        )

    assert transport.calls == []


async def test_get_channel_member_permissions() -> None:
    transport = MockTransport({"permissions": "3072"})

    permissions = await get_channel_member_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        456,
        implicit=True,
    )

    assert transport.last == (
        "GET",
        "/channels/123/permissions/member/456",
        {"params": {"implicit": True}},
    )
    assert permissions == Permission(3072)


async def test_get_channel_role_permissions() -> None:
    transport = MockTransport({"permissions": "1024"})

    permissions = await get_channel_role_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        789,
    )

    from zcord import MISSING

    assert transport.last == (
        "GET",
        "/channels/123/permissions/role/789",
        {"params": MISSING},
    )
    assert permissions == Permission(1024)


async def test_set_voice_channel_status() -> None:
    transport = MockTransport(None)

    await set_voice_channel_status(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        status="Chilling",
        reason="status update",
    )

    assert transport.last == (
        "PUT",
        "/channels/123/voice-status",
        {"json": {"status": "Chilling"}, "reason": "status update"},
    )

    with pytest.raises(ValueError, match="500 characters"):
        await set_voice_channel_status(
            transport,  # ty: ignore[invalid-argument-type]
            123,
            status="x" * 501,
        )


async def test_delete_channel() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await delete_channel(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        reason="old channel",
    )

    assert transport.last == (
        "DELETE",
        "/channels/41771983423143937",
        {"reason": "old channel"},
    )
    assert channel.id == Snowflake(41771983423143937)


async def test_edit_channel_permissions() -> None:
    transport = MockTransport(None)

    await edit_channel_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        456,
        allow=Permission.VIEW_CHANNEL,
        deny=Permission.SEND_MESSAGES,
        type=OverwriteType.MEMBER,
        reason="lock channel",
    )

    assert transport.last == (
        "PUT",
        "/channels/123/permissions/456",
        {
            "json": {
                "allow": Permission.VIEW_CHANNEL.value,
                "deny": Permission.SEND_MESSAGES.value,
                "type": OverwriteType.MEMBER.value,
            },
            "reason": "lock channel",
        },
    )


async def test_delete_channel_permissions() -> None:
    transport = MockTransport(None)

    await delete_channel_permissions(
        transport,  # ty: ignore[invalid-argument-type]
        123,
        456,
        reason="reset perms",
    )

    assert transport.last == (
        "DELETE",
        "/channels/123/permissions/456",
        {"reason": "reset perms"},
    )


async def test_get_channel_invite() -> None:
    transport = MockTransport([INVITE_PAYLOAD])

    invites = await get_channel_invite(
        transport,  # ty: ignore[invalid-argument-type]
        1057241425793798144,
    )

    assert transport.last == (
        "GET",
        "/channels/1057241425793798144/invites",
        {},
    )
    assert len(invites) == 1
    assert invites[0].code == "jvuBeT38"
    assert invites[0].channel is not None
    assert invites[0].channel.id == Snowflake(1057241425793798144)


async def test_create_channel_invite_with_file() -> None:
    from zcord._file import File

    transport = MockTransport(INVITE_PAYLOAD)
    target_users_file = File(b"id\n1\n", "users.csv", content_type="text/csv")

    invite = await create_channel_invite(
        transport,  # ty: ignore[invalid-argument-type]
        1057241425793798144,
        max_age=0,
        target_users_file=target_users_file,
        reason="onboard",
    )

    assert transport.last == (
        "POST",
        "/channels/1057241425793798144/invites",
        {
            "json": {"max_age": 0},
            "reason": "onboard",
            "files": {"target_users_file": target_users_file},
        },
    )
    file = transport.last[2]["files"]["target_users_file"]
    assert file.data == b"id\n1\n"
    assert file.filename == "users.csv"
    assert file.content_type == "text/csv"
    assert invite.code == "jvuBeT38"


async def test_follow_announcement_channel() -> None:
    transport = MockTransport(
        {"channel_id": "123456789012345678", "webhook_id": "987654321098765432"}
    )

    followed = await follow_announcement_channel(
        transport,  # ty: ignore[invalid-argument-type]
        111111111111111111,
        webhook_channel_id=222222222222222222,
        reason="crosspost updates",
    )

    assert transport.last == (
        "POST",
        "/channels/111111111111111111/followers",
        {
            "json": {"webhook_channel_id": 222222222222222222},
            "reason": "crosspost updates",
        },
    )
    assert followed.channel_id == Snowflake(123456789012345678)
    assert followed.webhook_id == Snowflake(987654321098765432)


async def test_trigger_typing_indicator() -> None:
    transport = MockTransport(None)

    await trigger_typing_indicator(
        transport,  # ty: ignore[invalid-argument-type]
        123,
    )

    assert transport.last == ("POST", "/channels/123/typing", {})


async def test_group_dm_add_recipient() -> None:
    transport = MockTransport(None)

    await group_dm_add_recipient(
        transport,  # ty: ignore[invalid-argument-type]
        123456789012345678,
        80351110224678912,
        access_token="oauth2-token",
        nick="Nelly",
    )

    assert transport.last == (
        "PUT",
        "/channels/123456789012345678/recipients/80351110224678912",
        {"json": {"access_token": "oauth2-token", "nick": "Nelly"}},
    )


async def test_group_dm_remove_recipient() -> None:
    transport = MockTransport(None)

    await group_dm_remove_recipient(
        transport,  # ty: ignore[invalid-argument-type]
        123456789012345678,
        80351110224678912,
    )

    assert transport.last == (
        "DELETE",
        "/channels/123456789012345678/recipients/80351110224678912",
        {},
    )


async def test_start_thread_from_message() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await start_thread_from_message(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        155117677105512449,
        name="bug report",
        auto_archive_duration=60,
        rate_limit_per_user=10,
        reason="new thread",
    )

    assert transport.last == (
        "POST",
        "/channels/41771983423143937/messages/155117677105512449/threads",
        {
            "json": {
                "name": "bug report",
                "auto_archive_duration": 60,
                "rate_limit_per_user": 10,
            },
            "reason": "new thread",
        },
    )
    assert channel.id == Snowflake(41771983423143937)


async def test_start_thread_without_message() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await start_thread_without_message(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        name="off-topic",
        type=ChannelType.PRIVATE_THREAD,
        invitable=False,
        rate_limit_per_user=5,
        reason="side chat",
    )

    assert transport.last == (
        "POST",
        "/channels/41771983423143937/threads",
        {
            "json": {
                "name": "off-topic",
                "type": 12,
                "invitable": False,
                "rate_limit_per_user": 5,
            },
            "reason": "side chat",
        },
    )
    assert channel.id == Snowflake(41771983423143937)


async def test_start_thread_in_forum_or_media_channel() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    channel = await start_thread_in_forum_or_media_channel(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        name="post",
        content="hello",
        auto_archive_duration=1440,
        rate_limit_per_user=5,
        applied_tags=[Snowflake(123)],
        flags=MessageFlag.SUPPRESS_EMBEDS,
        reason="new post",
    )

    assert transport.last == (
        "POST",
        "/channels/41771983423143937/threads",
        {
            "json": {
                "name": "post",
                "auto_archive_duration": 1440,
                "rate_limit_per_user": 5,
                "message": {"content": "hello", "flags": 4},
                "applied_tags": ["123"],
            },
            "reason": "new post",
        },
    )
    assert channel.id == Snowflake(41771983423143937)


async def test_start_thread_in_forum_or_media_channel_validation() -> None:
    transport = MockTransport(TEXT_CHANNEL_PAYLOAD)

    with pytest.raises(ValueError, match="message must include"):
        await start_thread_in_forum_or_media_channel(
            transport,  # ty: ignore[invalid-argument-type]
            41771983423143937,
            name="post",
        )

    with pytest.raises(ValueError, match="'flags' can only include"):
        await start_thread_in_forum_or_media_channel(
            transport,  # ty: ignore[invalid-argument-type]
            41771983423143937,
            name="post",
            content="hello",
            flags=MessageFlag.URGENT,
        )


async def test_join_thread() -> None:
    transport = MockTransport(None)

    await join_thread(transport, 41771983423143937)  # ty: ignore[invalid-argument-type]

    assert transport.last == (
        "PUT",
        "/channels/41771983423143937/thread-members/@me",
        {},
    )


async def test_add_thread_member() -> None:
    transport = MockTransport(None)

    await add_thread_member(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        80351110224678912,
    )

    assert transport.last == (
        "PUT",
        "/channels/41771983423143937/thread-members/80351110224678912",
        {},
    )


async def test_leave_thread() -> None:
    transport = MockTransport(None)

    await leave_thread(transport, 41771983423143937)  # ty: ignore[invalid-argument-type]

    assert transport.last == (
        "DELETE",
        "/channels/41771983423143937/thread-members/@me",
        {},
    )


async def test_remove_thread_member() -> None:
    transport = MockTransport(None)

    await remove_thread_member(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        80351110224678912,
    )

    assert transport.last == (
        "DELETE",
        "/channels/41771983423143937/thread-members/80351110224678912",
        {},
    )


async def test_get_thread_member() -> None:
    transport = MockTransport(
        {
            "id": "41771983423143937",
            "user_id": "80351110224678912",
            "join_timestamp": "2021-09-13T18:03:38.480000+00:00",
            "flags": 1,
        }
    )

    member = await get_thread_member(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        80351110224678912,
        with_member=True,
    )

    assert transport.last == (
        "GET",
        "/channels/41771983423143937/thread-members/80351110224678912",
        {"params": {"with_member": True}},
    )
    assert member.id == Snowflake(41771983423143937)
    assert member.user_id == Snowflake(80351110224678912)
    assert member.flags == 1


async def test_list_thread_members() -> None:
    transport = MockTransport(
        [
            {
                "id": "41771983423143937",
                "user_id": "80351110224678912",
                "join_timestamp": "2021-09-13T18:03:38.480000+00:00",
                "flags": 1,
            }
        ]
    )

    members = await list_thread_members(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        with_member=True,
        after=80351110224678912,
        limit=50,
    )

    assert transport.last == (
        "GET",
        "/channels/41771983423143937/thread-members",
        {
            "params": {
                "with_member": True,
                "after": 80351110224678912,
                "limit": 50,
            }
        },
    )
    assert len(members) == 1
    assert members[0].user_id == Snowflake(80351110224678912)


async def test_list_thread_members_limit_validation() -> None:
    transport = MockTransport([])

    with pytest.raises(ValueError, match="'limit' must be between 1-100"):
        await list_thread_members(
            transport,  # ty: ignore[invalid-argument-type]
            41771983423143937,
            limit=0,
        )


ARCHIVED_THREADS_PAYLOAD = {
    "threads": [
        TEXT_CHANNEL_PAYLOAD
        | {
            "type": 11,
            "thread_metadata": {
                "archived": True,
                "auto_archive_duration": 1440,
                "archive_timestamp": "2021-04-12T23:40:39.855793+00:00",
                "locked": False,
            },
        }
    ],
    "members": [
        {
            "id": "41771983423143937",
            "user_id": "80351110224678912",
            "join_timestamp": "2021-09-13T18:03:38.480000+00:00",
            "flags": 1,
        }
    ],
    "has_more": True,
}


async def test_list_public_archived_threads() -> None:
    transport = MockTransport(ARCHIVED_THREADS_PAYLOAD)
    before = datetime(2021, 4, 12, 23, 40, 39, tzinfo=UTC)

    page = await list_public_archived_threads(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        before=before,
        limit=10,
    )

    assert transport.last == (
        "GET",
        "/channels/41771983423143937/threads/archived/public",
        {
            "params": {
                "before": "2021-04-12T23:40:39+00:00",
                "limit": 10,
            }
        },
    )
    assert page.has_more is True
    assert page.threads[0].id == Snowflake(41771983423143937)
    assert page.members[0].user_id == Snowflake(80351110224678912)


async def test_list_private_archived_threads() -> None:
    transport = MockTransport(ARCHIVED_THREADS_PAYLOAD)

    page = await list_private_archived_threads(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        limit=5,
    )

    assert transport.last == (
        "GET",
        "/channels/41771983423143937/threads/archived/private",
        {"params": {"limit": 5}},
    )
    assert len(page.threads) == 1


async def test_list_joined_private_archived_threads() -> None:
    transport = MockTransport(ARCHIVED_THREADS_PAYLOAD)

    page = await list_joined_private_archived_threads(
        transport,  # ty: ignore[invalid-argument-type]
        41771983423143937,
        before=Snowflake(123),
        limit=5,
    )

    assert transport.last == (
        "GET",
        "/channels/41771983423143937/users/@me/threads/archived/private",
        {"params": {"before": "123", "limit": 5}},
    )
    assert page.has_more is True
