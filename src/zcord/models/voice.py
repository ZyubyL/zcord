"""https://docs.discord.com/developers/resources/voice"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar

from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.guild import GuildMember
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class VoiceRegion(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/voice#voice-region-object-voice-region-structure)
    """

    id: str
    """Unique ID for the region."""

    name: str
    """Name of the region."""

    optimal: bool
    """[`True`][] for a single server that is closest \
    to the current user's client."""

    deprecated: bool
    """Whether this is a deprecated voice region."""

    custom: bool
    """Whether this is a custom voice region (used for events/etc)."""


@dataclass(frozen=True, slots=True, kw_only=True)
class VoiceState(Model):
    """Represents a user's voice connection status.

    [Official docs](https://docs.discord.com/developers/resources/voice#voice-state-object-voice-state-structure)
    """

    guild_id: Snowflake | MISSING = MISSING
    """The guild ID this voice state is for."""

    channel_id: Snowflake | None = None
    """The channel ID this user is connected to."""

    user_id: Snowflake
    """The user ID this voice state is for."""

    member: GuildMember | MISSING = MISSING
    """The guild member this voice state is for."""

    session_id: str
    """The session ID for this voice state."""

    deaf: bool
    """Whether this user is deafened by the server."""

    mute: bool
    """Whether this user is muted by the server."""

    self_deaf: bool
    """Whether this user is locally deafened."""

    self_mute: bool
    """Whether this user is locally muted."""

    self_stream: bool | MISSING = MISSING
    """Whether this user is streaming using "Go Live"."""

    self_video: bool
    """Whether this user's camera is enabled."""

    suppress: bool
    """Whether this user's permission to speak is denied."""

    request_to_speak_timestamp: datetime | None = None
    """The time at which the user requested to speak."""

    _transforms: ClassVar = {
        "guild_id": Snowflake,
        "channel_id": Snowflake,
        "user_id": Snowflake,
        "member": GuildMember,
        "request_to_speak_timestamp": datetime.fromisoformat,
    }
