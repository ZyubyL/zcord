"""https://docs.discord.com/developers/resources/guild-scheduled-event"""

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING, Any, ClassVar, Literal

from zcord import _cdn, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.guild import GuildMember
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildScheduledEventRecurrenceRuleNWeekday(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-recurrence-rule-object-guild-scheduled-event-recurrence-rule-nweekday-structure)
    """

    n: Literal[1, 2, 3, 4, 5]
    """The week to reoccur on."""

    day: enums.GuildScheduledEventRecurrenceRuleWeekday
    """The day within the week to reoccur on."""

    _transforms: ClassVar = {
        "day": enums.GuildScheduledEventRecurrenceRuleWeekday,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildScheduledEventRecurrenceRule(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-recurrence-rule-object-guild-scheduled-event-recurrence-rule-structure)
    """

    start: datetime
    """Starting time of the recurrence interval."""

    end: datetime | None = None
    """Ending time of the recurrence interval."""

    frequency: enums.GuildScheduledEventRecurrenceRuleFrequency
    """How often the event occurs."""

    interval: int
    """The spacing between the events, defined by frequency."""

    by_weekday: (
        tuple[enums.GuildScheduledEventRecurrenceRuleWeekday, ...] | None
    ) = None
    """Tuple of specific days within a week for the event to recur on."""

    by_n_weekday: GuildScheduledEventRecurrenceRuleNWeekday | None = None
    """Tuple of specific days within a specific week to recur on."""

    by_month: (
        tuple[enums.GuildScheduledEventRecurrenceRuleMonth, ...] | None
    ) = None
    """Tuple of specific months to recur on."""

    by_month_day: tuple[int, ...] | None = None
    """Tuple of specific dates within a month to recur on."""

    by_year_day: tuple[int, ...] | None = None
    """Tuple of days within a year to recur on."""

    count: int | None = None
    """The total amount of times that the event is allowed to recur \
    before stopping."""

    _transforms: ClassVar = {
        "start": datetime.fromisoformat,
        "end": datetime.fromisoformat,
        "frequency": enums.GuildScheduledEventRecurrenceRuleFrequency,
        "by_weekday": enums.GuildScheduledEventRecurrenceRuleWeekday,
        "by_n_weekday": GuildScheduledEventRecurrenceRuleNWeekday,
        "by_month": enums.GuildScheduledEventRecurrenceRuleMonth,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildScheduledEventEntityMetadata(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-object-guild-scheduled-event-entity-metadata)
    """

    location: str | MISSING = MISSING
    """Location of the event."""


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildScheduledEventUser(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-user-object-guild-scheduled-event-user-structure)
    """

    guild_scheduled_event_id: Snowflake
    """The scheduled event id which the user subscribed to."""

    user: User
    """User which subscribed to an event."""

    member: GuildMember | MISSING = MISSING
    """Guild member data for this user for the guild \
    which this event belongs to."""

    _transforms: ClassVar = {
        "guild_scheduled_event_id": Snowflake,
        "user": User,
        "member": GuildMember,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildScheduledEvent(Model):
    """A representation of a scheduled event in a [`Guild`][zcord.models.Guild].

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-object-guild-scheduled-event-structure)
    """

    id: Snowflake
    """The ID of the scheduled event."""

    guild_id: Snowflake
    """The guild ID which the scheduled event belongs to."""

    channel_id: Snowflake | None = None
    """The channel ID in which the scheduled event will be hosted, \
    or [`None`][] if scheduled entity type is EXTERNAL."""

    creator_id: Snowflake | None | MISSING = MISSING
    """The ID of the user that created the scheduled event."""

    name: str
    """The name of the scheduled event."""

    description: str | None | MISSING = MISSING
    """The description of the scheduled event."""

    scheduled_start_time: datetime
    """The time the scheduled event will start."""

    scheduled_end_time: datetime | None = None
    """The time the scheduled event will end."""

    privacy_level: enums.GuildScheduledEventPrivacyLevel
    """The privacy level of the scheduled event."""

    status: enums.GuildScheduledEventStatus
    """The status of the scheduled event."""

    entity_type: enums.GuildScheduledEventEntityType
    """The type of the scheduled event."""

    entity_id: Snowflake | None = None
    """The ID of an entity associated with a guild scheduled event."""

    entity_metadata: GuildScheduledEventEntityMetadata | None = None
    """Additional metadata for the guild scheduled event."""

    creator: User | MISSING = MISSING
    """The user that created the scheduled event."""

    user_count: int | MISSING = MISSING
    """The number of users subscribed to the scheduled event."""

    image: str | None | MISSING = MISSING
    """The cover image hash of the scheduled event."""

    recurrence_rule: GuildScheduledEventRecurrenceRule | None = None
    """The definition for how often this event should recur."""

    # WARN: Undocumented
    guild_scheduled_event_exceptions: Any = MISSING
    sku_ids: Any = MISSING

    _transforms: ClassVar = {
        "id": Snowflake,
        "guild_id": Snowflake,
        "channel_id": Snowflake,
        "creator_id": Snowflake,
        "scheduled_start_time": datetime.fromisoformat,
        "scheduled_end_time": datetime.fromisoformat,
        "privacy_level": enums.GuildScheduledEventPrivacyLevel,
        "status": enums.GuildScheduledEventStatus,
        "entity_type": enums.GuildScheduledEventEntityType,
        "entity_id": Snowflake,
        "entity_metadata": GuildScheduledEventEntityMetadata,
        "creator": User,
        "recurrence_rule": GuildScheduledEventRecurrenceRule,
    }

    def image_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The scheduled event cover image URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.image is None or self.image is MISSING:
            return None
        return _cdn.guild_scheduled_event_cover(
            scheduled_event_id=self.id,
            asset_hash=self.image,
            ext=ext,
            size=size,
        )
