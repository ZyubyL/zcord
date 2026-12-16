"""https://docs.discord.com/developers/resources/audit-log"""

from dataclasses import dataclass
from typing import Any, ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.auto_moderation import AutoModerationRule
from zcord.models.base import Model
from zcord.models.channel import Channel
from zcord.models.guild import Integration
from zcord.models.guild_scheduled_event import GuildScheduledEvent
from zcord.models.user import User
from zcord.models.webhook import Webhook
from zcord.snowflake import Snowflake


# TODO: AuditLog exceptions thingy (2026/12/09)
# TODO: https://docs.discord.com/developers/resources/audit-log#audit-log-change-object-audit-log-change-exceptions#audit-log-change-object-audit-log-change-exceptions
@dataclass(frozen=True, slots=True, kw_only=True)
class AuditLogChange(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/audit-log#audit-log-change-object-audit-log-change-exceptions#audit-log-change-object-audit-log-change-structure)
    """

    new_value: Any | MISSING = MISSING
    """New value of the key."""

    old_value: Any | MISSING = MISSING
    """Old value of the key."""

    key: str
    """Name of the changed entity, with a few exceptions."""


@dataclass(frozen=True, slots=True, kw_only=True)
class OptionalAuditEntryInfo(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/audit-log#audit-log-entry-object-optional-audit-entry-info)
    """

    application_id: Snowflake
    """ID of the app whose permissions were targeted."""

    auto_moderation_rule_name: str
    """Name of the Auto Moderation rule that was triggered."""

    auto_moderation_rule_trigger_type: str
    """Trigger type of the Auto Moderation rule that was triggered."""

    channel_id: Snowflake
    """Channel in which the entities were targeted."""

    count: str
    """Number of entities that were targeted, or number of position updates."""

    delete_member_days: str
    """Number of days after which inactive members were kicked."""

    id: Snowflake
    """ID of the overwritten entity."""

    members_removed: str
    """Number of members removed by the prune."""

    message_id: Snowflake
    """ID of the message that was targeted."""

    role_name: str | MISSING = MISSING
    """Name of the role if type is `ROLE`."""

    type: enums.OptionalAuditEntryInfoType
    """Type of overwritten entity."""

    integration_type: str
    """The type of integration which performed the action."""

    status: str
    """The new voice channel status."""

    _transforms: ClassVar = {
        "application_id": Snowflake,
        "channel_id": Snowflake,
        "id": Snowflake,
        "message_id": Snowflake,
        "type": enums.OptionalAuditEntryInfoType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class AuditLogEntry(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/audit-log#audit-log-entry-object-audit-log-entry-structure)
    """

    target_id: str | None = None
    """ID of the affected entity (webhook, user, role, etc.)."""

    changes: tuple[AuditLogChange, ...] | MISSING = MISSING
    """Changes made to the `target_id`."""

    user_id: Snowflake | None = None
    """User or app that made the changes."""

    id: Snowflake
    """ID of the entry."""

    action_type: enums.AuditLogEvent
    """Type of action that occurred."""

    options: OptionalAuditEntryInfo | MISSING = MISSING
    """Additional info for certain event types."""

    reason: str | MISSING = MISSING
    """Reason for the change."""

    _transforms: ClassVar = {
        "changes": AuditLogChange,
        "user_id": Snowflake,
        "id": Snowflake,
        "action_type": enums.AuditLogEvent,
        "options": OptionalAuditEntryInfo,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class AuditLog(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/audit-log#audit-log-object-audit-log-structure)
    """

    # application_commands: tuple[ApplicationCommand, ...]
    """List of application commands referenced in the audit log."""

    audit_log_entries: tuple[AuditLogEntry, ...]
    """List of audit log entries, sorted from most to least recent."""

    auto_moderation_rules: tuple[AutoModerationRule, ...]
    """List of auto moderation rules referenced in the audit log."""

    guild_scheduled_events: tuple[GuildScheduledEvent, ...]
    """List of guild scheduled events referenced in the audit log."""

    integrations: tuple[Integration, ...]
    """List of partial integration objects."""

    threads: tuple[Channel, ...]
    """List of threads referenced in the audit log."""

    users: tuple[User, ...]
    """List of users referenced in the audit log."""

    webhooks: tuple[Webhook, ...]
    """List of webhooks referenced in the audit log."""

    _transforms: ClassVar = {
        # "application_commands": ApplicationCommand,
        "audit_log_entries": AuditLogEntry,
        "auto_moderation_rules": AutoModerationRule,
        "guild_scheduled_events": GuildScheduledEvent,
        "integrations": Integration,
        "threads": Channel,
        "users": User,
        "webhooks": Webhook,
    }
