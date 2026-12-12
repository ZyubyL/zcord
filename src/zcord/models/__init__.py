"""Discord API models collection."""

from zcord.models.application import (
    Application,
    ApplicationIntegrationTypeConfiguration,
    InstallParams,
)
from zcord.models.application_identity_profile import (
    ApplicationIdentity,
    ApplicationIdentityProfile,
    DynamicField,
    Media,
    PrimaryProfileData,
    ProfileData,
)
from zcord.models.application_role_connection_metadata import (
    ApplicationRoleConnectionMetadata,
)
from zcord.models.audit_log import (
    AuditLog,
    AuditLogChange,
    AuditLogEntry,
    OptionalAuditEntryInfo,
)
from zcord.models.auto_moderation import (
    ActionMetadata,
    AutoModerationAction,
    AutoModerationRule,
    TriggerMetadata,
)
from zcord.models.channel import (
    Channel,
    DefaultReaction,
    FollowedChannel,
    ForumTag,
    Overwrite,
    ThreadMember,
    ThreadMetadata,
)
from zcord.models.emoji import Emoji
from zcord.models.entitlement import Entitlement
from zcord.models.guild import (
    Ban,
    Guild,
    GuildMember,
    GuildOnboarding,
    GuildPreview,
    GuildWidget,
    GuildWidgetSettings,
    Integration,
    IntegrationAccount,
    IntegrationApplication,
    OnboardingPrompt,
    PromptOption,
    WelcomeScreen,
    WelcomeScreenChannel,
)
from zcord.models.guild_scheduled_event import (
    GuildScheduledEvent,
    GuildScheduledEventEntityMetadata,
    GuildScheduledEventRecurrenceRule,
    GuildScheduledEventRecurrenceRuleNWeekday,
)
from zcord.models.guild_template import GuildTemplate
from zcord.models.invite import Invite, InviteMetadata, InviteStageInstance  # ty: ignore[deprecated]
from zcord.models.lobby import Lobby, LobbyMember
from zcord.models.user import AvatarDecorationData, User

__all__ = [
    "ActionMetadata",
    "Application",
    "ApplicationIdentity",
    "ApplicationIdentityProfile",
    "ApplicationIntegrationTypeConfiguration",
    "ApplicationRoleConnectionMetadata",
    "AuditLog",
    "AuditLogChange",
    "AuditLogEntry",
    "AutoModerationAction",
    "AutoModerationRule",
    "AvatarDecorationData",
    "Ban",
    "Channel",
    "DefaultReaction",
    "DynamicField",
    "Emoji",
    "Entitlement",
    "FollowedChannel",
    "ForumTag",
    "Guild",
    "GuildMember",
    "GuildOnboarding",
    "GuildPreview",
    "GuildScheduledEvent",
    "GuildScheduledEventEntityMetadata",
    "GuildScheduledEventRecurrenceRule",
    "GuildScheduledEventRecurrenceRuleNWeekday",
    "GuildTemplate",
    "GuildWidget",
    "GuildWidgetSettings",
    "InstallParams",
    "Integration",
    "IntegrationAccount",
    "IntegrationApplication",
    "Invite",
    "InviteMetadata",
    "InviteStageInstance",
    "Lobby",
    "LobbyMember",
    "Media",
    "OnboardingPrompt",
    "OptionalAuditEntryInfo",
    "Overwrite",
    "PrimaryProfileData",
    "ProfileData",
    "PromptOption",
    "ThreadMember",
    "ThreadMetadata",
    "TriggerMetadata",
    "User",
    "WelcomeScreen",
    "WelcomeScreenChannel",
]
