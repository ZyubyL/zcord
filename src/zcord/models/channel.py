"""https://docs.discord.com/developers/resources/channel"""

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING, ClassVar, Literal

from zcord import bitfields, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord.models.guild import GuildMember


@dataclass(frozen=True, slots=True, kw_only=True)
class ChannelPosition(Model):
    """Request data for modifying guild channel positions."""

    id: Snowflake
    """Channel ID."""

    position: int | None | MISSING = MISSING
    """Sorting position of the channel \
    (channels with the same position are sorted by ID)."""

    lock_permissions: bool | None | MISSING = MISSING
    """Syncs the permission overwrites with the new parent, \
    if moving to a new category."""

    parent_id: Snowflake | None | MISSING = MISSING
    """The new parent ID for the channel that is moved."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "parent_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ForumTag(Model):
    """An object that represents a tag that is able to be applied \
    to a thread in a `GUILD_FORUM` or `GUILD_MEDIA` channel.

    [Official docs](https://docs.discord.com/developers/resources/channel#forum-tag-object-forum-tag-structure)
    """

    id: Snowflake
    """The ID of the tag."""

    name: str
    """The name of the tag."""

    moderated: bool
    """Whether this tag can only be added to or removed from threads \
    by members with the \
    [`MANAGE_THREADS`][zcord.bitfields.Permission.MANAGE_THREADS] permission."""

    emoji_id: Snowflake | None
    """The ID of a guild's custom emoji."""

    emoji_name: str | None
    """The unicode character of the emoji."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "emoji_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class DefaultReaction(Model):
    """An object that specifies the emoji to use as the default way \
    to react to a `GUILD_FORUM` or `GUILD_MEDIA` channel post.

    [Official docs](https://docs.discord.com/developers/resources/channel#default-reaction-object-default-reaction-structure)
    """

    emoji_id: Snowflake | None
    """The ID of a guild's custom emoji."""

    emoji_name: str | None
    """The unicode character of the emoji."""

    _transforms: ClassVar = {
        "emoji_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ThreadMember(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/channel#thread-member-object-thread-member-structure)
    """

    id: Snowflake | MISSING = MISSING
    """The ID of the thread."""

    user_id: Snowflake | MISSING = MISSING
    """The ID of the user."""

    join_timestamp: datetime
    """The time the current user last joined the thread."""

    # NOTE: Undocumented
    flags: int
    """The user's thread flags."""

    member: GuildMember | MISSING = MISSING
    """The member object for the user."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "user_id": Snowflake,
        "join_timestamp": datetime.fromisoformat,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ThreadMetadata(Model):
    """Contains a number of thread-specific channel fields \
    that are not needed by other channel types.

    [Official docs](https://docs.discord.com/developers/resources/channel#thread-metadata-object-thread-metadata-structure)
    """

    archived: bool
    """Whether the thread is archived."""

    auto_archive_duration: Literal[60, 1440, 4320, 10080]
    """Duration in minutes to stop showing in the channel list \
    after inactivity."""

    archive_timestamp: datetime
    """Timestamp when the thread's archive status was last changed, \
    used for calculating recent activity."""

    locked: bool
    """Whether the thread is locked; when a thread is locked, only users with \
    [`MANAGE_THREADS`][zcord.bitfields.Permission.MANAGE_THREADS] \
    can interact with it."""

    invitable: bool | MISSING = MISSING
    """Whether non-moderators can add other non-moderators to a thread.\
    Only available on private threads."""

    create_timestamp: datetime | None | MISSING = MISSING
    """Timestamp when the thread was created.
    Only populated for threads created after 2022-01-09."""

    _transforms: ClassVar = {
        "archive_timestamp": datetime.fromisoformat,
        "create_timestamp": datetime.fromisoformat,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Overwrite(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/channel#overwrite-object-overwrite-structure)
    """

    id: Snowflake
    """Role or user ID."""

    type: enums.OverwriteType
    """The type of overwritten entity."""

    allow: bitfields.Permission
    """The bitwise value of all allowed permissions."""

    deny: bitfields.Permission
    """The bitwise value of all disallowed permissions."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.OverwriteType,
        "allow": bitfields.Permission,
        "deny": bitfields.Permission,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class FollowedChannel(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/channel#followed-channel-object-followed-channel-structure)
    """

    channel_id: Snowflake
    """The source channel ID."""

    webhook_id: Snowflake
    """Created target webhook ID."""

    _transforms: ClassVar = {
        "channel_id": Snowflake,
        "webhook_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Channel(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-channel-structure)
    """

    id: Snowflake
    """The ID of the channel."""

    type: enums.ChannelType
    """The type of channel."""

    guild_id: Snowflake | MISSING = MISSING
    """The ID of the guild the channel is in."""

    position: int | MISSING = MISSING
    """Sorting position of the channel."""

    permission_overwrites: tuple[Overwrite, ...] | MISSING = MISSING
    """Explicit permission overwrites for members and roles."""

    name: str | None | MISSING = MISSING
    """The name of the channel."""

    topic: str | None | MISSING = MISSING
    """The channel topic."""

    nsfw: bool | MISSING = MISSING
    """Whether the channel is NSFW."""

    last_message_id: Snowflake | None | MISSING = MISSING
    """The ID of the last message sent (or thread created) in this channel \
    (may not point to an existing resource)."""

    bitrate: int | MISSING = MISSING
    """The bitrate (in bits) of the voice channel."""

    user_limit: int | None | MISSING = MISSING
    """The user limit of the voice channel.

    Notes:
        `0` means no limit.
    """

    rate_limit_per_user: int | MISSING = MISSING
    """Duration in seconds seconds a user has to wait \
    before sending another message

    Notes:
        bots, as well as users with the permission \
        [`MANAGE_MESSAGES`][zcord.bitfields.Permission.MANAGE_MESSAGES] or \
        [`MANAGE_CHANNELS`][zcord.bitfields.Permission.MANAGE_CHANNELS], \
        are unaffected.
    """

    recipients: tuple[User, ...] | MISSING = MISSING
    """The recipients of the private channel, excluding the requesting user."""

    icon: str | None | MISSING = MISSING
    """The group DM's icon hash."""

    owner_id: Snowflake | MISSING = MISSING
    """The ID of the owner of the group DM or thread."""

    application_id: Snowflake | MISSING = MISSING
    """The ID of the application that manages the group DM."""

    managed: bool | MISSING = MISSING
    """Whether the group DM is managed by an application."""

    parent_id: Snowflake | None | MISSING = MISSING
    """The ID of the parent category/channel for the guild channel/thread."""

    last_pin_timestamp: datetime | None | MISSING = MISSING
    """When the last pinned message was pinned, if any."""

    rtc_region: str | None | MISSING = MISSING
    """The voice region ID for the voice channel."""

    video_quality_mode: enums.VideoQualityMode | MISSING = MISSING
    """The camera video quality mode of the voice channel."""

    message_count: int | MISSING = MISSING
    """The number of messages (not including the initial message \
    or deleted messages) in a thread (if the thread was created \
    before July 1, 2022, it stops counting at 50)."""

    member_count: int | MISSING = MISSING
    """An approximate count of users in a thread, stops counting at 50."""

    thread_metadata: ThreadMetadata | MISSING = MISSING
    """Thread-specific channel metadata."""

    member: ThreadMember | MISSING = MISSING
    """Thread member object for the current user if they have joined the thread.
    """

    default_auto_archive_duration: (
        Literal[60, 1440, 4320, 10080] | None | MISSING
    ) = MISSING
    """Default duration in minutes for newly created threads \
    to stop showing in the channel list after inactivity."""

    permissions: bitfields.Permission | MISSING = MISSING
    """Computed permissions for the invoking user in the channel, \
    including overwrites."""

    app_permissions: bitfields.Permission | MISSING = MISSING
    """Computed permissions for the bot user in the channel, \
    including overwrites."""

    flags: bitfields.ChannelFlag | MISSING = MISSING
    """The channel's flags."""

    total_message_sent: int | MISSING = MISSING
    """The number of messages ever sent in a thread; \
    similar to `message_count` on message creation, \
    but will not decrement the number when a message is deleted."""

    available_tags: tuple[ForumTag, ...] | MISSING = MISSING
    """The tags that can be used in a thread-only channel."""

    applied_tags: tuple[Snowflake, ...] | MISSING = MISSING
    """The IDs of tags that are applied to a thread in a thread-only channel."""

    default_reaction_emoji: DefaultReaction | None | MISSING = MISSING
    """The emoji to show in the add reaction button on a thread \
    in a thread-only channel."""

    default_thread_rate_limit_per_user: int | MISSING = MISSING
    """Default duration in seconds a user has to wait \
    before sending another message in newly created threads.
    This field is copied to the thread at creation time \
    and does not live update."""

    default_sort_order: enums.SortOrderType | None | MISSING = MISSING
    """The default sort order of a thread-only channel's threads."""

    default_forum_layout: enums.ForumLayoutType | MISSING = MISSING
    """The default layout of a thread-only channel."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.ChannelType,
        "guild_id": Snowflake,
        "permission_overwrites": Overwrite,
        "last_message_id": Snowflake,
        "recipients": User,
        "owner_id": Snowflake,
        "application_id": Snowflake,
        "parent_id": Snowflake,
        "last_pin_timestamp": datetime.fromisoformat,
        "video_quality_mode": enums.VideoQualityMode,
        "thread_metadata": ThreadMetadata,
        "member": ThreadMember,
        "permissions": bitfields.Permission,
        "app_permissions": bitfields.Permission,
        "flags": bitfields.ChannelFlag,
        "available_tags": ForumTag,
        "applied_tags": Snowflake,
        "default_reaction_emoji": DefaultReaction,
        "default_sort_order": enums.SortOrderType,
        "default_forum_layout": enums.ForumLayoutType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ThreadList(Model):
    """Response shape for thread list endpoints.

    [Official docs](https://docs.discord.com/developers/resources/channel#list-public-archived-threads)
    """

    threads: tuple[Channel, ...]
    """Archived threads."""

    members: tuple[ThreadMember, ...]
    """A thread member object for each returned thread \
    the current user joined."""

    has_more: bool | MISSING = MISSING
    """Whether there may be more threads on a later page."""

    _transforms: ClassVar = {
        "threads": Channel,
        "members": ThreadMember,
    }
