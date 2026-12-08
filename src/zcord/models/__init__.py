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
    "DynamicField",
    "InstallParams",
    "Media",
    "OptionalAuditEntryInfo",
    "PrimaryProfileData",
    "ProfileData",
    "TriggerMetadata",
    "User",
]
