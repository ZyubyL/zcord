"""https://docs.discord.com/developers/resources/auto-moderation"""

from dataclasses import dataclass
from typing import ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class ActionMetadata(Model):
    """[`AutoModerationAction`][zcord.models.AutoModerationAction] metadata.

    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-action-object-action-metadata)
    """

    channel_id: Snowflake | MISSING = MISSING
    """Channel to which user content should be logged."""

    duration_seconds: int | MISSING = MISSING
    """Timeout duration in seconds."""

    custom_message: str | None | MISSING = MISSING
    """Additional explanation that will be shown to members \
    whenever their message is blocked."""

    _transforms: ClassVar = {
        "channel_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class AutoModerationAction(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-action-object-auto-moderation-action-structure)
    """

    type: enums.ActionType
    """The type of action."""

    metadata: ActionMetadata | MISSING = MISSING
    """Additional metadata needed during execution \
    for this specific action type."""

    _transforms: ClassVar = {
        "type": enums.ActionType,
        "metadata": ActionMetadata,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class TriggerMetadata(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-rule-object-trigger-metadata)
    """

    keyword_filter: tuple[str, ...] | MISSING = MISSING
    """Substrings which will be searched for in content."""

    regex_patterns: tuple[str, ...] | MISSING = MISSING
    """Regular expression patterns which will be matched against content."""

    presets: tuple[enums.KeywordPresetType, ...] | MISSING = MISSING
    """The internally pre-defined wordsets which will be searched for \
    in content."""

    allow_list: tuple[str, ...] | MISSING = MISSING
    """Substrings which should not trigger the rule."""

    mention_total_limit: int | MISSING = MISSING
    """Total number of unique role and user mentions allowed per message."""

    mention_raid_protection_enabled: bool | MISSING = MISSING
    """Whether to automatically detect mention raids."""

    _transforms: ClassVar = {
        "presets": enums.KeywordPresetType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class AutoModerationRule(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-rule-object-auto-moderation-rule-structure)
    """

    id: Snowflake
    """The id of this rule."""

    guild_id: Snowflake
    """The id of the guild which this rule belongs to."""

    name: str
    """The rule name."""

    creator_id: Snowflake
    """The user which first created this rule."""

    event_type: enums.EventType
    """The rule event type."""

    trigger_type: enums.TriggerType
    """The rule trigger type."""

    trigger_metadata: TriggerMetadata
    """The rule trigger metadata."""

    actions: tuple[AutoModerationAction, ...]
    """The actions which will execute when the rule is triggered."""

    enabled: bool
    """Whether the rule is enabled."""

    exempt_roles: tuple[Snowflake, ...]
    """The role IDs that should not be affected by the rule."""

    exempt_channels: tuple[Snowflake, ...]
    """The channel ids that should not be affected by the rule."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "guild_id": Snowflake,
        "creator_id": Snowflake,
        "event_type": enums.EventType,
        "trigger_type": enums.TriggerType,
        "trigger_metadata": TriggerMetadata,
        "actions": AutoModerationAction,
        "exempt_roles": Snowflake,
        "exempt_channels": Snowflake,
    }
