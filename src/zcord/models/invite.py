"""https://docs.discord.com/developers/resources/invite"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar
from warnings import deprecated

from zcord import bitfields, enums
from zcord.missing import MISSING
from zcord.models.application import Application
from zcord.models.base import Model
from zcord.models.channel import Channel
from zcord.models.guild import Guild, GuildMember
from zcord.models.guild_scheduled_event import GuildScheduledEvent
from zcord.models.role import Role
from zcord.models.user import User


@dataclass(frozen=True, slots=True, kw_only=True)
class GetTargetUsersJobStatusResponse(Model):
    """Response for [Get target users job status endpoint](https://docs.discord.com/developers/resources/invite#get-target-users-job-status)"""

    status: enums.GetTargetUsersJobStatusCode
    """Status code for the job"""

    total_users: int
    """Total users to process."""

    processed_users: int
    """Amount of processed users."""

    created_at: datetime
    """When the job was created."""

    completed_at: datetime | None = None
    """When the job finished."""

    error_message: str | None = None
    """The error message for when the job failed."""

    _transforms: ClassVar = {
        "status": enums.GetTargetUsersJobStatusCode,
        "created_at": datetime.fromisoformat,
        "completed_at": datetime.fromisoformat,
    }


@deprecated("Discord has deprecated InviteStageInstance")
@dataclass(frozen=True, slots=True, kw_only=True)
class InviteStageInstance(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/invite#invite-stage-instance-object-invite-stage-instance-structure)
    """

    members: tuple[GuildMember, ...]
    """The members speaking in the Stage."""

    participant_count: int
    """The number of users in the Stage."""

    speaker_count: int
    """The number of users speaking in the Stage."""

    topic: str
    """The topic of the Stage instance."""

    _transforms: ClassVar = {
        "members": GuildMember,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class InviteMetadata(Model):
    """Extra information about an invite, will extend the invite object.

    [Official docs](https://docs.discord.com/developers/resources/invite#invite-metadata-object-invite-metadata-structure)
    """

    uses: int
    """Number of times this invite has been used."""

    max_uses: int
    """Max number of times this invite can be used."""

    max_age: int
    """Duration (in seconds) after which the invite expires."""

    temporary: bool
    """Whether this invite only grants temporary membership."""

    created_at: datetime
    """When this invite was created."""

    _transforms: ClassVar = {
        "created_at": datetime.fromisoformat,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Invite(Model):
    """Represents a code that when used, \
    adds a user to a guild or group DM channel.

    [Official docs](https://docs.discord.com/developers/resources/invite#invite-object-invite-structure)
    """

    type: enums.InviteType | MISSING = MISSING
    """The type of invite."""

    code: str
    """The invite code (unique ID)."""

    guild: Guild | MISSING = MISSING
    """The guild this invite is for."""

    channel: Channel | None = None
    """The channel this invite is for."""

    inviter: User | MISSING = MISSING
    """The user who created the invite."""

    target_type: enums.InviteTargetType | MISSING = MISSING
    """The type of target for this voice channel invite."""

    target_user: User | MISSING = MISSING
    """The user whose stream to display for this voice channel stream invite."""

    target_application: Application | MISSING = MISSING
    """The embedded application to open for this voice channel \
    embedded application invite."""

    approximate_presence_count: int | MISSING = MISSING
    """Approximate count of online members."""

    approximate_member_count: int | MISSING = MISSING
    """Approximate count of total members."""

    expires_at: datetime | None = None
    """The expiration date of this invite."""

    guild_scheduled_event: GuildScheduledEvent | MISSING = MISSING
    """Guild scheduled event data, only included if `guild_scheduled_event_id` \
    contains a valid guild scheduled event id."""

    flags: bitfields.GuildInviteFlag
    """Guild invite flags for guild invites."""

    roles: tuple[Role, ...] | MISSING = MISSING
    """The roles assigned to the user upon accepting the invite."""

    uses: int | MISSING = MISSING
    """How many times this invite has been used."""

    _transforms: ClassVar = {
        "type": enums.InviteType,
        "guild": Guild,
        "channel": Channel,
        "inviter": User,
        "target_type": enums.InviteTargetType,
        "target_user": User,
        "target_application": Application,
        "expires_at": datetime.fromisoformat,
        "guild_scheduled_event": GuildScheduledEvent,
        "flags": bitfields.GuildInviteFlag,
        "roles": Role,
    }
