"""https://docs.discord.com/developers/resources/stage-instance"""

from dataclasses import dataclass
from typing import ClassVar

from zcord import enums
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class StageInstance(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/stage-instance#stage-instance-object-stage-instance-structure)
    """

    id: Snowflake
    """The ID of this Stage instance."""

    guild_id: Snowflake
    """The guild ID of the associated Stage channel."""

    channel_id: Snowflake
    """The ID of the associated Stage channel."""

    topic: str
    """The topic of the Stage instance."""

    privacy_level: enums.PrivacyLevel
    """The privacy level of the Stage instance."""

    # WARN: Deprecated
    discoverable_disabled: bool
    """Whether or not Stage Discovery is disabled."""

    guild_scheduled_event_id: Snowflake | None = None
    """The ID of the scheduled event for this Stage instance."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "guild_id": Snowflake,
        "channel_id": Snowflake,
        "privacy_level": enums.PrivacyLevel,
        "guild_scheduled_event_id": Snowflake,
    }
