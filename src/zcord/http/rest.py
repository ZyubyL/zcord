"""Discord REST API."""

import warnings
from typing import TYPE_CHECKING, Any, Literal

from zcord import errors
from zcord._file import File
from zcord.bitfields import (
    ApplicationFlag,
    ChannelFlag,
    GuildMemberFlag,
    MessageFlag,
    Permission,
    SystemChannelFlag,
)
from zcord.enums import (
    AuditLogEvent,
    ChannelType,
    DefaultMessageNotificationLevel,
    EntitlementOwnerType,
    ExplicitContentFilterLevel,
    ForumLayoutType,
    GuildScheduledEventEntityType,
    GuildScheduledEventPrivacyLevel,
    GuildScheduledEventStatus,
    InviteTargetType,
    Locale,
    OnboardingMode,
    OverwriteType,
    SortOrderType,
    VerificationLevel,
    VideoQualityMode,
    WidgetStyle,
)
from zcord.missing import MISSING
from zcord.models.application import (
    ActivityInstance,
    Application,
    InstallParams,
)
from zcord.models.application_identity_profile import (
    ApplicationIdentity,
    ApplicationIdentityProfile,
)
from zcord.models.application_role_connection_metadata import (
    ApplicationRoleConnectionMetadata,
)
from zcord.models.audit_log import AuditLog
from zcord.models.auto_moderation import (
    AutoModerationAction,
    AutoModerationRule,
    TriggerMetadata,
)
from zcord.models.base import Model, Payload, _dump_value
from zcord.models.channel import (
    Channel,
    ChannelPosition,
    DefaultReaction,
    FollowedChannel,
    ForumTag,
    Overwrite,
    ThreadList,
    ThreadMember,
)
from zcord.models.emoji import Emoji
from zcord.models.entitlement import Entitlement
from zcord.models.guild import (
    Ban,
    BulkBanResult,
    Guild,
    GuildMember,
    GuildOnboarding,
    GuildPreview,
    GuildWidget,
    GuildWidgetSettings,
    IncidentsData,
    Integration,
    OnboardingPrompt,
    WelcomeScreen,
    WelcomeScreenChannel,
)
from zcord.models.guild_scheduled_event import (
    GuildScheduledEvent,
    GuildScheduledEventEntityMetadata,
    GuildScheduledEventRecurrenceRule,
    GuildScheduledEventUser,
)
from zcord.models.guild_template import GuildTemplate
from zcord.models.invite import GetTargetUsersJobStatusResponse, Invite
from zcord.models.message import Message
from zcord.models.role import Role, RoleColors, RolePosition
from zcord.models.user import User
from zcord.models.voice import VoiceRegion
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from datetime import datetime

    from zcord._image_data import ImageData
    from zcord.enums import (
        ApplicationEventWebhookStatus,
        ApplicationIntegrationType,
        EventType,
        TriggerType,
        WebhookEventBodyType,
    )
    from zcord.http.transport import Body, Transport
    from zcord.models.application_identity_profile import ProfileData
    from zcord.models.message import AllowedMentions, AttachmentRequest, Embed

__all__ = (
    "add_guild_member",
    "add_guild_member_role",
    "add_target_user",
    "begin_guild_prune",
    "bulk_add_target_users",
    "bulk_delete_target_users",
    "bulk_guild_ban",
    "consume_an_entitlement",
    "create_application_emoji",
    "create_auto_moderation_rule",
    "create_channel_invite",
    "create_guild_ban",
    "create_guild_channel",
    "create_guild_emoji",
    "create_guild_role",
    "create_guild_scheduled_event",
    "create_guild_template",
    "create_test_entitlement",
    "delete_application_emoji",
    "delete_application_identity",
    "delete_auto_moderation_rule",
    "delete_channel",
    "delete_channel_permissions",
    "delete_guild_emoji",
    "delete_guild_integration",
    "delete_guild_role",
    "delete_guild_scheduled_event",
    "delete_guild_template",
    "delete_invite",
    "delete_test_entitlement",
    "edit_channel_permissions",
    "edit_current_application",
    "follow_announcement_channel",
    "get_application_activity_instance",
    "get_application_emoji",
    "get_application_identities_by_external_id",
    "get_application_identities_by_user_id",
    "get_application_identity_profile",
    "get_application_role_connection_metadata_records",
    "get_auto_moderation_rule",
    "get_channel",
    "get_channel_invite",
    "get_channel_member_permissions",
    "get_channel_message",
    "get_channel_messages",
    "get_channel_role_permissions",
    "get_current_application",
    "get_current_bot_application_information",
    "get_current_user",
    "get_entitlement",
    "get_guild",
    "get_guild_audit_log",
    "get_guild_ban",
    "get_guild_bans",
    "get_guild_channels",
    "get_guild_emoji",
    "get_guild_integrations",
    "get_guild_invites",
    "get_guild_member",
    "get_guild_member_permissions",
    "get_guild_onboarding",
    "get_guild_preview",
    "get_guild_prune_count",
    "get_guild_role",
    "get_guild_role_member_counts",
    "get_guild_role_permissions",
    "get_guild_roles",
    "get_guild_scheduled_event",
    "get_guild_scheduled_event_users",
    "get_guild_template",
    "get_guild_templates",
    "get_guild_vanity_url",
    "get_guild_voice_regions",
    "get_guild_welcome_screen",
    "get_guild_widget",
    "get_guild_widget_image",
    "get_guild_widget_settings",
    "get_invite",
    "get_target_users",
    "get_target_users_job_status",
    "get_thread_member",
    "get_user",
    "group_dm_add_recipient",
    "group_dm_remove_recipient",
    "leave_thread",
    "list_active_guild_threads",
    "list_application_emojis",
    "list_auto_moderation_rules_for_guid",
    "list_entitlements",
    "list_guild_emojis",
    "list_guild_members",
    "list_joined_private_archived_threads",
    "list_private_archived_threads",
    "list_public_archived_threads",
    "list_scheduled_events_for_guild",
    "list_thread_members",
    "modify_application_emoji",
    "modify_auto_moderation_rule",
    "modify_channel",
    "modify_current_member",
    "modify_guild",
    "modify_guild_channel_positions",
    "modify_guild_emoji",
    "modify_guild_incident_actions",
    "modify_guild_member",
    "modify_guild_onboarding",
    "modify_guild_role",
    "modify_guild_role_positions",
    "modify_guild_scheduled_event",
    "modify_guild_template",
    "modify_guild_welcome_screen",
    "modify_guild_widget",
    "remove_guild_ban",
    "remove_guild_member",
    "remove_guild_member_role",
    "remove_target_user",
    "remove_thread_member",
    "search_guild_members",
    "set_voice_channel_status",
    "start_thread_from_message",
    "start_thread_without_message",
    "sync_guild_template",
    "trigger_typing_indicator",
    "update_application_identity_profile",
    "update_target_users",
)


def _json(**fields: Any) -> dict[str, Any] | MISSING:
    """Build a JSON object, skipping MISSING fields."""
    return {
        k: _dump_value(v) for k, v in fields.items() if v is not MISSING
    } or MISSING


async def _request(
    transport: Transport, method: str, path: str, **kwargs: Any
) -> Body:
    return await transport.request(method, path, **kwargs)


async def _request_dict(
    transport: Transport, method: str, path: str, **kwargs: Any
) -> dict[str, Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, dict):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _request_list(
    transport: Transport, method: str, path: str, **kwargs: Any
) -> list[Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, list):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _model[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs: Any
) -> T:
    return model._from_payload(
        await _request_dict(transport, method, path, **kwargs)
    )


async def _models[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs: Any
) -> list[T]:
    return [
        model._from_payload(item)
        for item in await _request_list(transport, method, path, **kwargs)
    ]


def _check_range(
    name: str, value: int | None | MISSING, *, low: int, high: int
) -> None:
    """Inclusive range checker."""
    if value is not None and value is not MISSING and not low <= value <= high:
        raise ValueError(
            f"'{name}' must be between {low} and {high} (got {value})"
        )


def _check_str_len(
    name: str, value: str | None | MISSING, *, low: int, high: int
) -> None:
    """Inclusive range checker for str."""
    if (
        value is not None
        and value is not MISSING
        and not low <= len(value) <= high
    ):
        raise ValueError(
            f"'{name}' length must be between {low} and {high} "
            f"(got {len(value)})"
        )


async def get_current_bot_application_information(
    transport: Transport,
) -> Application:
    """Get the bot's application object.

    https://docs.discord.com/developers/topics/oauth2#get-current-bot-application-information
    """
    return await _model(
        transport, Application, "GET", "/oauth2/applications/@me"
    )


async def get_current_user(transport: Transport) -> User:
    """Get the user object of the requester's account."""
    return await _model(transport, User, "GET", "/users/@me")


async def get_user(transport: Transport, user_id: int | Snowflake) -> User:
    """Get a user object for a given user ID."""
    return await _model(transport, User, "GET", f"/users/{user_id}")


async def update_application_identity_profile(
    transport: Transport,
    application_id: int | Snowflake,
    user_id: int | Snowflake,
    provider_issued_user_id: str,
    *,
    username: str | MISSING = MISSING,
    data: ProfileData | MISSING = MISSING,
) -> None:
    """Update a user's application identity profile.

    https://docs.discord.com/developers/resources/application-identity-profile#update-application-identity-profile

    Args:
        application_id:
            The ID of your application.
        user_id:
            The Discord user ID.
        provider_issued_user_id:
            The user's ID in your system.
        username:
            The user's username in your system.
        data:
            The profile data to update.

            Notes:
                The `data` field is fully replaced on every `PATCH`. \
                If you include data in your request body, the entire previous \
                data payload is overwritten and any fields you omit are lost. \
                Always send the complete set of data you want stored. \
                If you omit data from the request body entirely, \
                existing data is left untouched.
    """
    await _request(
        transport,
        "PATCH",
        f"/applications/{application_id}/users/{user_id}/identities/{provider_issued_user_id}/profile",
        json=_json(username=username, data=data),
    )


async def get_application_identity_profile(
    transport: Transport,
    application_id: int | Snowflake,
    user_id: int | Snowflake,
    provider_issued_user_id: str,
) -> ApplicationIdentityProfile:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identity-profile

    Args:
        application_id:
            The ID of your application.
        user_id:
            The Discord user ID
        provider_issued_user_id:
            The user's ID in your system.
    """
    return await _model(
        transport,
        ApplicationIdentityProfile,
        "GET",
        f"/applications/{application_id}/users/{user_id}/identities/{provider_issued_user_id}/profile",
    )


async def get_application_identities_by_user_id(
    transport: Transport,
    user_id: int | Snowflake,
    application_id: int | Snowflake,
) -> list[ApplicationIdentity]:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identities-by-user-id

    Args:
        user_id:
            The Discord user ID.
        application_id:
            The ID of your application.
    """
    body = await _request_dict(
        transport,
        "GET",
        f"/users/{user_id}/application-identities/{application_id}",
    )
    return [
        ApplicationIdentity._from_payload(item) for item in body["identities"]
    ]


async def get_application_identities_by_external_id(
    transport: Transport,
    application_id: int | Snowflake,
    provider_type: str,
    provider_issued_user_id: str,
    *,
    provider_id: str | MISSING = MISSING,
) -> list[ApplicationIdentity]:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identities-by-external-id

    Args:
        application_id:
            The ID of your application.
        provider_type:
            The external account provider type.
        provider_issued_user_id:
            The user's ID in the external system.
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID.
    """
    body = await _request_dict(
        transport,
        "GET",
        f"/applications/{application_id}/application-identities/{provider_type}/{provider_issued_user_id}",
        params=_json(provider_id=provider_id),
    )
    return [
        ApplicationIdentity._from_payload(item) for item in body["identities"]
    ]


async def delete_application_identity(
    transport: Transport,
    user_id: int | Snowflake,
    application_id: int | Snowflake,
    provider_type: str,
    provider_issued_user_id: str,
    *,
    provider_id: str | MISSING = MISSING,
) -> None:
    """https://docs.discord.com/developers/resources/application-identity-profile#delete-application-identity

    Args:
        user_id:
            The Discord user ID.
        application_id:
            The ID of your application.
        provider_type:
            The external account provider type.
        provider_issued_user_id:
            The user's ID in the external system.
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID.
    """
    await _request(
        transport,
        "POST",
        f"/users/{user_id}/application-identities/{application_id}/{provider_type}/{provider_issued_user_id}/delete",
        json=_json(provider_id=provider_id),
    )


async def get_application_role_connection_metadata_records(
    transport: Transport,
    application_id: int | Snowflake,
) -> list[ApplicationRoleConnectionMetadata]:
    """https://docs.discord.com/developers/resources/application-role-connection-metadata#get-application-role-connection-metadata-records"""
    return await _models(
        transport,
        ApplicationRoleConnectionMetadata,
        "GET",
        f"/applications/{application_id}/role-connections/metadata",
    )


# async def update_application_role_connection_metadata_records(
#     transport: Transport,
#     application_id: int | Snowflake,
# ) -> list[ApplicationRoleConnectionMetadata]:
#     """https://docs.discord.com/developers/resources/application-role-connection-metadata#update-application-role-connection-metadata-records"""
#     return await _models(
#         transport,
#         ApplicationRoleConnectionMetadata,
#         "PUT",
#         f"/applications/{application_id}/role-connections/metadata",
#     )


async def get_current_application(transport: Transport) -> Application:
    """Get the application associated with the requesting bot user.

    https://docs.discord.com/developers/resources/application#get-current-application
    """
    return await _model(transport, Application, "GET", "/applications/@me")


async def edit_current_application(
    transport: Transport,
    *,
    custom_install_url: str | MISSING = MISSING,
    description: str | MISSING = MISSING,
    role_connections_verification_url: str | MISSING = MISSING,
    install_params: InstallParams | MISSING = MISSING,
    integration_types_config: dict[ApplicationIntegrationType, Any]
    | MISSING = MISSING,
    flags: ApplicationFlag | MISSING = MISSING,
    icon: ImageData | None | MISSING = MISSING,
    cover_image: ImageData | None | MISSING = MISSING,
    interactions_endpoint_url: str | MISSING = MISSING,
    tags: list[str] | MISSING = MISSING,
    event_webhooks_url: str | MISSING = MISSING,
    event_webhooks_status: ApplicationEventWebhookStatus | MISSING = MISSING,
    event_webhooks_types: list[WebhookEventBodyType] | MISSING = MISSING,
) -> Application:
    """Edit properties of the app associated with the requesting bot user.

    https://docs.discord.com/developers/resources/application#edit-current-application

    Args:
        custom_install_url:
            Default custom authorization URL for the app.
        description:
            Description of the app.
        role_connections_verification_url:
            Role connection verification URL for the app.
        install_params:
            Settings for the app's default in-app authorization link.
        integration_types_config:
            Default scopes and permissions for each supported installation \
            context. Value for each key is an integration type \
            configuration object.
        flags:
            App's public flags.
        icon:
            Icon for the app
        cover_image:
            Default rich presence invite cover image for the app.
        interactions_endpoint_url:
            Interactions endpoint URL for the app.
        tags:
            List of tags describing the content and functionality of the app \
            (max of 20 characters per tag). Max of 5 tags.
        event_webhooks_url:
            Event webhooks URL for the app to receive webhook events.
        event_webhooks_status:
            If webhook events are enabled for the app.
        event_webhooks_types:
            List of Webhook event types to subscribe to.
    """
    _editable_flags = (
        ApplicationFlag.GATEWAY_PRESENCE_LIMITED
        | ApplicationFlag.GATEWAY_GUILD_MEMBERS_LIMITED
        | ApplicationFlag.GATEWAY_MESSAGE_CONTENT_LIMITED
    )
    if flags is not MISSING and flags & ~_editable_flags:
        raise ValueError("only limited intent flags can be edited")

    if tags is not MISSING:
        if len(tags) > 5 or any(len(tag) > 20 for tag in tags):
            raise ValueError(
                "can only add up to 5 tags, with 20 chars limit for each tag"
            )
        if len(set(tags)) != len(tags):
            raise ValueError("tags must be unique")

    return await _model(
        transport,
        Application,
        "PATCH",
        "/applications/@me",
        json=_json(
            custom_install_url=custom_install_url,
            description=description,
            role_connections_verification_url=role_connections_verification_url,
            install_params=install_params,
            integration_types_config=integration_types_config,
            flags=flags,
            icon=icon,
            cover_image=cover_image,
            interactions_endpoint_url=interactions_endpoint_url,
            tags=tags,
            event_webhooks_url=event_webhooks_url,
            event_webhooks_status=event_webhooks_status,
            event_webhooks_types=event_webhooks_types,
        ),
    )


async def get_application_activity_instance(
    transport: Transport, application_id: int | Snowflake, instance_id: str
) -> ActivityInstance:
    """https://docs.discord.com/developers/resources/application#get-application-activity-instance"""
    return await _model(
        transport,
        ActivityInstance,
        "GET",
        f"/applications/{application_id}/activity-instances/{instance_id}",
    )


async def get_guild_audit_log(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake | MISSING = MISSING,
    action_type: AuditLogEvent | MISSING = MISSING,
    before: int | Snowflake | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> AuditLog:
    """Get the guild's audit log.

    https://docs.discord.com/developers/resources/audit-log#get-guild-audit-log

    Args:
        user_id:
            Entries from a specific user ID.
        action_type:
            Entries for a specific audit log event.
        before:
            Entries with ID less than a specific audit log entry ID.
        after:
            Entries with ID greater than a specific audit log entry ID.
        limit:
            Maximum number of entries (between 1-100) to return, defaults to 50.

    Notes:
        - If `before` is provided, the list of \
        [`AuditLogEntry`][zcord.models.AuditLogEntry] will be ordered \
        **newest to oldest**.
        - If however `after` is provided, the list of `AuditLogEntry` \
        will be ordered **oldest to newest**.
        - If neither is provided, the list defaults to show latest entry first.

    Raises:
        ValueError:
            - `before` must be older than `after`.
            - `limit` must be between 1 and 100.
    """
    if before is not MISSING and after is not MISSING and before < after:
        raise ValueError("'before' must be older than 'after'.")

    _check_range("limit", limit, low=1, high=100)

    return await _model(
        transport,
        AuditLog,
        "GET",
        f"/guilds/{guild_id}/audit-logs",
        params=_json(
            user_id=user_id,
            action_type=action_type,
            before=before,
            after=after,
            limit=limit,
        ),
    )


async def list_auto_moderation_rules_for_guid(
    transport: Transport,
    guild_id: int | Snowflake,
) -> list[AutoModerationRule]:
    """Get a list of all auto moderation rules currently configured \
    for the guild.

    https://docs.discord.com/developers/resources/auto-moderation#list-auto-moderation-rules-for-guild
    """
    return await _models(
        transport,
        AutoModerationRule,
        "GET",
        f"/guilds/{guild_id}/auto-moderation/rules",
    )


async def get_auto_moderation_rule(
    transport: Transport,
    guild_id: int | Snowflake,
    auto_moderation_rule_id: int | Snowflake,
) -> AutoModerationRule:
    """Get an auto moderation rule.

    https://docs.discord.com/developers/resources/auto-moderation#get-auto-moderation-rule
    """
    return await _model(
        transport,
        AutoModerationRule,
        "GET",
        f"/guilds/{guild_id}/auto-moderation/rules/{auto_moderation_rule_id}",
    )


async def create_auto_moderation_rule(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str,
    event_type: EventType,
    trigger_type: TriggerType,
    trigger_metadata: TriggerMetadata | MISSING = MISSING,
    actions: list[AutoModerationAction],
    enabled: bool | MISSING = MISSING,
    exempt_roles: list[int | Snowflake] | MISSING = MISSING,
    exempt_channels: list[int | Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> AutoModerationRule:
    """Create a new auto moderation rule.

    https://docs.discord.com/developers/resources/auto-moderation#create-auto-moderation-rule

    Args:
        name:
            The rule name.
        event_type:
            The event type.
        trigger_type:
            The trigger type.
        trigger_metadata:
            The trigger metadata.
        actions:
            The actions which will execute when the rule is triggered.
        enabled:
            Whether the rule is enabled (False by default)
        exempt_roles:
            The role ids that should not be affected by the rule (Max 20).
        exempt_channels:
            The channel ids that should not be affected by the rule (Max 50).
        reason:
            The reason for this action.

    Raises:
        ValueError:
            - can only add up to 20 `exempt_roles`.
            - can only add up to 50 `exempt_channels`.
    """
    if exempt_roles is not MISSING and len(exempt_roles) >= 20:
        raise ValueError("can only add up to 20 'exempt_roles'")

    if exempt_channels is not MISSING and len(exempt_channels) >= 50:
        raise ValueError("can only add up to 50 'exempt_channels'")

    return await _model(
        transport,
        AutoModerationRule,
        "POST",
        f"/guilds/{guild_id}/auto-moderation/rules",
        json=_json(
            name=name,
            event_type=event_type,
            trigger_type=trigger_type,
            trigger_metadata=trigger_metadata,
            actions=actions,
            enabled=enabled,
            exempt_roles=exempt_roles,
            exempt_channels=exempt_channels,
        ),
        reason=reason,
    )


async def modify_auto_moderation_rule(
    transport: Transport,
    guild_id: int | Snowflake,
    auto_moderation_rule_id: int | Snowflake,
    *,
    name: str | MISSING = MISSING,
    event_type: EventType | MISSING = MISSING,
    trigger_metadata: TriggerMetadata | MISSING = MISSING,
    actions: list[AutoModerationAction] | MISSING = MISSING,
    enabled: bool | MISSING = MISSING,
    exempt_roles: list[int | Snowflake] | MISSING = MISSING,
    exempt_channels: list[int | Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> AutoModerationRule:
    """Modify an existing auto moderation rule.

    https://docs.discord.com/developers/resources/auto-moderation#modify-auto-moderation-rule

    Args:
        name:
            The rule name.
        event_type:
            The event type.
        trigger_metadata:
            The trigger metadata.
        actions:
            The actions which will execute when the rule is triggered.
        enabled:
            Whether the rule is enabled (False by default)
        exempt_roles:
            The role ids that should not be affected by the rule (Max 20).
        exempt_channels:
            The channel ids that should not be affected by the rule (Max 50).
        reason:
            The reason for this action.

    Raises:
        ValueError:
            - can only add up to 20 `exempt_roles`.
            - can only add up to 50 `exempt_channels`.
    """
    if exempt_roles is not MISSING and len(exempt_roles) >= 20:
        raise ValueError("can only add up to 20 'exempt_roles'")

    if exempt_channels is not MISSING and len(exempt_channels) >= 50:
        raise ValueError("can only add up to 50 'exempt_channels'")

    return await _model(
        transport,
        AutoModerationRule,
        "PATCH",
        f"/guilds/{guild_id}/auto-moderation/rules/{auto_moderation_rule_id}",
        json=_json(
            name=name,
            event_type=event_type,
            trigger_metadata=trigger_metadata,
            actions=actions,
            enabled=enabled,
            exempt_roles=exempt_roles,
            exempt_channels=exempt_channels,
        ),
        reason=reason,
    )


async def delete_auto_moderation_rule(
    transport: Transport,
    guild_id: int | Snowflake,
    auto_moderation_rule_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Delete an auto moderation rule.

    https://docs.discord.com/developers/resources/auto-moderation#delete-auto-moderation-rule

    Args:
        reason:
            The reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/auto-moderation/rules/{auto_moderation_rule_id}",
        reason=reason,
    )


async def get_channel(
    transport: Transport,
    channel_id: int | Snowflake,
) -> Channel:
    """Get a channel by ID.

    https://docs.discord.com/developers/resources/channel#get-channel
    """
    return await _model(transport, Channel, "GET", f"/channels/{channel_id}")


async def modify_channel(
    transport: Transport,
    channel_id: int | Snowflake,
    channel_type: ChannelType,
    *,
    name: str | MISSING = MISSING,
    type: Literal[ChannelType.GUILD_ANNOUNCEMENT, ChannelType.GUILD_TEXT]
    | MISSING = MISSING,
    position: int | MISSING = MISSING,
    topic: str | MISSING = MISSING,
    nsfw: bool | MISSING = MISSING,
    rate_limit_per_user: int | MISSING = MISSING,
    bitrate: int | MISSING = MISSING,
    user_limit: int | MISSING = MISSING,
    permission_overwrites: list[Overwrite] | MISSING = MISSING,
    parent_id: int | Snowflake | MISSING = MISSING,
    rtc_region: str | None | MISSING = MISSING,
    video_quality_mode: int | MISSING = MISSING,
    default_auto_archive_duration: int | MISSING = MISSING,
    default_thread_rate_limit_per_user: int | MISSING = MISSING,
    flags: ChannelFlag | MISSING = MISSING,
    available_tags: list[ForumTag] | MISSING = MISSING,
    default_reaction_emoji: DefaultReaction | MISSING = MISSING,
    default_sort_order: SortOrderType | MISSING = MISSING,
    default_forum_layout: ForumLayoutType | MISSING = MISSING,
    icon: ImageData | MISSING = MISSING,
    archived: bool | MISSING = MISSING,
    auto_archive_duration: Literal[60, 1440, 4320, 10080] | MISSING = MISSING,
    locked: bool | MISSING = MISSING,
    invitable: bool | MISSING = MISSING,
    applied_tags: list[Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> Channel:
    """Update a channel's settings.

    https://docs.discord.com/developers/resources/channel#modify-channel

    Args:
        channel_id:
            ID of the channel to update.
        channel_type:
            Current type of the channel. The allowed fields depend on this.
        name:
            Channel name (1-100 characters).
        type:
            New channel type. Only text/announcement conversion is supported.
        position:
            Sorting position of the channel.
        topic:
            Channel topic.
        nsfw:
            Whether the channel is age-restricted.
        rate_limit_per_user:
            Seconds a user must wait before sending another message (0-21600).
        bitrate:
            Bitrate (in bits) of the voice or stage channel.
        user_limit:
            User limit of the voice or stage channel (0 means no limit).
        permission_overwrites:
            Channel or category permission overwrites.
        parent_id:
            ID of the new parent category.
        rtc_region:
            Voice region ID; `None` selects automatic region.
        video_quality_mode:
            Camera video quality mode of the voice channel.
        default_auto_archive_duration:
            Default auto-archive duration for newly created threads, in minutes.
        default_thread_rate_limit_per_user:
            Initial slowmode for newly created threads, in seconds.
        flags:
            Channel flags.
        available_tags:
            Tags that can be used in a forum or media channel.
        default_reaction_emoji:
            Default reaction emoji for forum or media posts.
        default_sort_order:
            Default sort order for forum or media posts.
        default_forum_layout:
            Default layout for forum posts.
        icon:
            Base64-encoded icon for a group DM.
        archived:
            Whether the thread is archived.
        auto_archive_duration:
            Thread auto-archive duration, in minutes.
        locked:
            Whether the thread is locked.
        invitable:
            Whether non-moderators can add others to a private thread.
        applied_tags:
            IDs of tags applied to a forum or media thread.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            If `name`, `rate_limit_per_user`, `flags`, or message content
            is invalid.
    """
    _check_str_len("name", name, low=1, high=100)

    if channel_type == ChannelType.GUILD_TEXT and type not in (
        MISSING,
        ChannelType.GUILD_ANNOUNCEMENT,
    ):
        raise ValueError(
            "GUILD_TEXT channel can only be converted to GUILD_ANNOUNCEMENT"
        )
    if channel_type == ChannelType.GUILD_ANNOUNCEMENT and type not in (
        MISSING,
        ChannelType.GUILD_TEXT,
    ):
        raise ValueError(
            "GUILD_ANNOUNCEMENT channel can only be converted to GUILD_TEXT"
        )

    allowed: tuple[str, ...]
    if channel_type == ChannelType.GROUP_DM:
        allowed = ("name", "icon")
    elif channel_type in (
        ChannelType.ANNOUNCEMENT_THREAD,
        ChannelType.PRIVATE_THREAD,
        ChannelType.PUBLIC_THREAD,
    ):
        allowed = (
            "name",
            "archived",
            "auto_archive_duration",
            "locked",
            "invitable",
            "rate_limit_per_user",
            "flags",
            "applied_tags",
        )
    elif channel_type == ChannelType.GUILD_TEXT:
        allowed = (
            "name",
            "type",
            "position",
            "topic",
            "nsfw",
            "rate_limit_per_user",
            "permission_overwrites",
            "parent_id",
            "default_auto_archive_duration",
            "flags",
            "default_thread_rate_limit_per_user",
        )
    elif channel_type == ChannelType.GUILD_ANNOUNCEMENT:
        allowed = (
            "name",
            "type",
            "position",
            "topic",
            "nsfw",
            "permission_overwrites",
            "parent_id",
            "default_auto_archive_duration",
            "flags",
        )
    elif channel_type in (ChannelType.GUILD_FORUM, ChannelType.GUILD_MEDIA):
        allowed = (
            "name",
            "position",
            "topic",
            "nsfw",
            "rate_limit_per_user",
            "permission_overwrites",
            "parent_id",
            "default_auto_archive_duration",
            "flags",
            "default_thread_rate_limit_per_user",
            "available_tags",
            "default_reaction_emoji",
            "default_sort_order",
            "default_forum_layout",
        )
    elif channel_type in (
        ChannelType.GUILD_VOICE,
        ChannelType.GUILD_STAGE_VOICE,
    ):
        allowed = (
            "name",
            "position",
            "nsfw",
            "rate_limit_per_user",
            "bitrate",
            "user_limit",
            "permission_overwrites",
            "parent_id",
            "rtc_region",
            "video_quality_mode",
            "flags",
        )
    elif channel_type in (
        ChannelType.GUILD_CATEGORY,
        ChannelType.GUILD_DIRECTORY,
    ):
        allowed = ("name", "position", "permission_overwrites", "flags")
    else:
        raise TypeError(f"cannot modify channel type {channel_type!r}")

    payload = {
        "name": name,
        "rate_limit_per_user": rate_limit_per_user,
        "icon": icon,
        "archived": archived,
        "auto_archive_duration": auto_archive_duration,
        "locked": locked,
        "invitable": invitable,
        "applied_tags": applied_tags,
        "position": position,
        "permission_overwrites": permission_overwrites,
        "flags": flags,
        "nsfw": nsfw,
        "parent_id": parent_id,
        "topic": topic,
        "default_auto_archive_duration": default_auto_archive_duration,
        "default_thread_rate_limit_per_user": (
            default_thread_rate_limit_per_user
        ),
        "available_tags": available_tags,
        "default_reaction_emoji": default_reaction_emoji,
        "default_sort_order": default_sort_order,
        "default_forum_layout": (
            default_forum_layout
            if channel_type == ChannelType.GUILD_FORUM
            else MISSING
        ),
        "type": type,
        "bitrate": bitrate,
        "user_limit": user_limit,
        "rtc_region": rtc_region,
        "video_quality_mode": video_quality_mode,
    }
    return await _model(
        transport,
        Channel,
        "PATCH",
        f"/channels/{channel_id}",
        json=_json(**{key: payload[key] for key in allowed}),
        reason=reason,
    )


async def get_channel_member_permissions(
    transport: Transport,
    channel_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    implicit: bool | MISSING = MISSING,
) -> Permission:
    """Returns the member's computed permissions in the channel, \
    including their roles and member-specific overwrites. \
    Threads use their parent channel's overwrites.

    https://docs.discord.com/developers/resources/channel#get-channel-member-permissions

    Args:
        implicit:
            Whether to apply implicit permission masking for missing \
            `VIEW_CHANNEL` or voice/stage `CONNECT`. \
            Not applied when the target member is a bot.
    """
    response = await _request_dict(
        transport,
        "GET",
        f"/channels/{channel_id}/permissions/member/{user_id}",
        params=_json(implicit=implicit),
    )
    return Permission(int(response["permissions"]))


async def get_channel_role_permissions(
    transport: Transport,
    channel_id: int | Snowflake,
    role_id: int | Snowflake,
    *,
    implicit: bool | MISSING = MISSING,
) -> Permission:
    """Returns the permissions granted by the specified role together with \
    `@everyone`, applying their channel overwrites. \
    Other roles and member-specific overwrites are not included. \
    Threads use their parent channel's overwrites.

    https://docs.discord.com/developers/resources/channel#get-channel-role-permissions

    Args:
        implicit:
            Whether to apply implicit permission masking for missing \
            `VIEW_CHANNEL` or voice/stage `CONNECT`. \
    """
    response = await _request_dict(
        transport,
        "GET",
        f"/channels/{channel_id}/permissions/role/{role_id}",
        params=_json(implicit=implicit),
    )
    return Permission(int(response["permissions"]))


async def set_voice_channel_status(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    status: str | None | MISSING = MISSING,
    reason: str | None = None,
) -> None:
    """Set a voice channel's status.

    Requires the `SET_VOICE_CHANNEL_STATUS` permission, and additionally \
    the `MANAGE_CHANNELS` permission if the current user is not connected \
    to the voice channel.
    Users who are connected to the voice channel do not need the `CONNECT` \
    permission.

    https://docs.discord.com/developers/resources/channel#set-voice-channel-status

    Args:
        status:
            New voice channel status (up to 500 characters).
        reason:
            The reason for this change.

    Raises:
        ValueError:
            `status` cannnot be longer than 500 characters.
    """
    if status is not None and status is not MISSING and len(status) > 500:
        raise ValueError("'status' cannot be longer than 500 characters")
    await _request(
        transport,
        "PUT",
        f"/channels/{channel_id}/voice-status",
        json=_json(status=status),
        reason=reason,
    )


async def delete_channel(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> Channel:
    """Delete a channel, or close a private message.

    Requires the `MANAGE_CHANNELS` permission for the guild, \
    or `MANAGE_THREADS` if the channel is a thread.
    Deleting a category does not delete its child channels; \
    they will have their `parent_id` removed.

    https://docs.discord.com/developers/resources/channel#delete/close-channel

    Args:
        reason:
            The reason to delete the channel.

    Warning:
        Deleting a guild channel cannot be undone. \
        Use this with caution, as it is impossible to undo this action \
        when performed on a guild channel.
        In contrast, when used with a private message, it is possible to undo \
        the action by opening a private message with the recipient again.
    """
    return await _model(
        transport,
        Channel,
        "DELETE",
        f"/channels/{channel_id}",
        reason=reason,
    )


async def edit_channel_permissions(
    transport: Transport,
    channel_id: int | Snowflake,
    overwrite_id: int | Snowflake,
    *,
    allow: Permission | None | MISSING = MISSING,
    deny: Permission | None | MISSING = MISSING,
    type: OverwriteType,
    reason: str | None = None,
) -> None:
    """Edit the channel permission overwrites for a user or role in a channel.

    Only usable for guild channels. \
    Requires the `MANAGE_ROLES` permission. \
    Only permissions your bot has in the guild or parent channel \
    (if applicable) can be allowed/denied \
    (unless your bot has a `MANAGE_ROLES` overwrite in the channel).

    https://docs.discord.com/developers/resources/channel#edit-channel-permissions

    Args:
        allow:
            The bitwise value of all allowed permissions.
        deny:
            The bitwise value of all disallowed permissions.
        type:
            The type of overwrite.
        reason:
            The reason for this change.
    """
    await _request(
        transport,
        "PUT",
        f"/channels/{channel_id}/permissions/{overwrite_id}",
        json=_json(allow=allow, deny=deny, type=type),
        reason=reason,
    )


async def delete_channel_permissions(
    transport: Transport,
    channel_id: int | Snowflake,
    overwrite_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Delete a channel permission overwrite for a user or role in a channel.

    Only usable for guild channels. Requires the `MANAGE_ROLES` permission.

    https://docs.discord.com/developers/resources/channel#delete-channel-permission

    Args:
        reason:
            The reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/channels/{channel_id}/permissions/{overwrite_id}",
        reason=reason,
    )


async def get_channel_invite(
    transport: Transport, channel_id: int | Snowflake
) -> list[Invite]:
    """Get all channel invites.

    Requires the `MANAGE_CHANNELS` permission.

    https://docs.discord.com/developers/resources/channel#get-channel-invites
    """
    return await _models(
        transport, Invite, "GET", f"/channels/{channel_id}/invites"
    )


async def create_channel_invite(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    max_age: int | MISSING = MISSING,
    max_uses: int | MISSING = MISSING,
    temporary: bool | MISSING = MISSING,
    unique: bool | MISSING = MISSING,
    target_type: InviteTargetType | MISSING = MISSING,
    target_user_id: int | Snowflake | MISSING = MISSING,
    target_application_id: int | Snowflake | MISSING = MISSING,
    target_users_file: File | MISSING = MISSING,
    target_user_ids: list[int | Snowflake] | MISSING = MISSING,
    role_ids: list[int | Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> Invite:
    """Create a new invite object for the channel.

    Only usable for guild channels.
    Requires the `CREATE_INSTANT_INVITE` permission.

    https://docs.discord.com/developers/resources/channel#create-channel-invite

    Args:
        max_age:
            Duration of invite in seconds before expiry, or 0 for never. \
            Must be between 0 and 604800 (7 days). Defaults to 24 hours.
        max_uses:
            Max number of uses or 0 for unlimited. Must be between 0 and 100. \
            Defaults to unlimited.
        temporary:
            Whether this invite only grants temporary membership. \
            Defaults to False.
        unique:
            If True, don't try to reuse a similar invite. \
            Defaults to False.
        target_type:
            The type of target for this voice channel invite.
        target_user_id:
            The ID of the user whose stream to display for this invite, \
            required if `target_type` is `STREAM`, \
            the user must be streaming in the channel
        target_application_id:
            The ID of the embedded application to open for this invite, \
            required if `target_type` is `EMBEDDED_APPLICATION`, \
            the application must have the `EMBEDDED` flag.
        target_users_file:
            A csv file with a single column of user IDs for all the users \
            able to accept this invite.
        target_user_ids:
            An array of IDs of all users able to see and accept this invite. \
            Max of 1000 IDs.
        role_ids:
            The role IDs for roles in the guild given to the users \
            that accept this invite.

    Raises:
        ValueError:
            - `target_user_id` is required if `target_type` is `STREAM`
            - `target_application_id` is required if `target_type` \
            is `EMBEDDED_APPLICATION`
            - `target_users_file` and `target_user_ids` are mutually exclusive
            - cannot add more than 1000 `target_user_ids`
    """
    match target_type:
        case InviteTargetType.STREAM:
            target_application_id = MISSING
            if target_user_id is MISSING:
                raise ValueError(
                    "'target_user_id' is required if 'target_type' is 'STREAM'"
                )
        case InviteTargetType.EMBEDDED_APPLICATION:
            target_user_id = MISSING
            if target_application_id is MISSING:
                raise ValueError(
                    "'target_application_id' is required if "
                    "'target_type' is 'EMBEDDED_APPLICATION'"
                )

    if target_users_file is not MISSING and target_user_ids is not MISSING:
        raise ValueError(
            "'target_users_file' and 'target_user_ids' are mutually exclusive"
        )
    if target_user_ids is not MISSING and len(target_user_ids) > 1000:
        raise ValueError("cannot add more than 1000 'target_user_ids'")

    json: dict[str, Any] | MISSING = _json(
        max_age=max_age,
        max_uses=max_uses,
        temporary=temporary,
        unique=unique,
        target_type=target_type,
        target_user_id=target_user_id,
        target_application_id=target_application_id,
        target_user_ids=target_user_ids,
        role_ids=role_ids,
    )
    if json is MISSING:
        json = {}
    kwargs: dict[str, Any] = {}
    if target_users_file is not MISSING:
        kwargs["files"] = {"target_users_file": target_users_file}
    return await _model(
        transport,
        Invite,
        "POST",
        f"/channels/{channel_id}/invites",
        json=json,
        reason=reason,
        **kwargs,
    )


async def follow_announcement_channel(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    webhook_channel_id: int | Snowflake,
    reason: str | None = None,
) -> FollowedChannel:
    """Follow an Announcement Channel to send messages to a target channel.

    Requires the `MANAGE_WEBHOOKS` permission in the target channel.

    https://docs.discord.com/developers/resources/channel#follow-announcement-channel

    Args:
        webhook_channel_id:
            ID of target channel.
        reason:
            Reason for the action.
    """
    return await _model(
        transport,
        FollowedChannel,
        "POST",
        f"/channels/{channel_id}/followers",
        json=_json(webhook_channel_id=webhook_channel_id),
        reason=reason,
    )


async def trigger_typing_indicator(
    transport: Transport, channel_id: int | Snowflake
) -> None:
    """Post a typing indicator for the specified channel, \
    which expires after 10 seconds.

    https://docs.discord.com/developers/resources/channel#trigger-typing-indicator
    """
    await _request(transport, "POST", f"/channels/{channel_id}/typing")


async def group_dm_add_recipient(
    transport: Transport,
    channel_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    access_token: str,
    nick: str,
) -> None:
    """Adds a recipient to a Group DM using their access token.

    https://docs.discord.com/developers/resources/channel#group-dm-add-recipient

    Args:
        access_token:
            Access token of a user that has granted your app the `gdm.join` \
            scope.
        nick:
            Nickname of the user being added.
    """
    await _request(
        transport,
        "PUT",
        f"/channels/{channel_id}/recipients/{user_id}",
        json=_json(access_token=access_token, nick=nick),
    )


async def group_dm_remove_recipient(
    transport: Transport, channel_id: int | Snowflake, user_id: int | Snowflake
) -> None:
    """Removes a recipient from a Group DM.

    https://docs.discord.com/developers/resources/channel#group-dm-remove-recipient
    """
    await _request(
        transport, "DELETE", f"/channels/{channel_id}/recipients/{user_id}"
    )


async def start_thread_from_message(
    transport: Transport,
    channel_id: int | Snowflake,
    message_id: int | Snowflake,
    *,
    name: str,
    auto_archive_duration: Literal[60, 1440, 4320, 10080] | MISSING = MISSING,
    rate_limit_per_user: int | None | MISSING = MISSING,
    reason: str | None = None,
) -> Channel:
    """Creates a new thread from an existing message.

    https://docs.discord.com/developers/resources/channel#start-thread-from-message

    Args:
        name:
            1-100 character channel name.
        auto_archive_duration:
            The thread will stop showing in the channel list after \
            `auto_archive_duration` minutes of inactivity, \
            can be set to: 60, 1440, 4320, 10080.
        rate_limit_per_user:
            Amount of seconds a user has to wait before \
            sending another message (0-21600).
        reason:
            Reason for the action.

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `rate_limit_per_user` must be between 0 and 21600.
    """
    _check_str_len("name", name, low=1, high=100)
    _check_range("rate_limit_per_user", rate_limit_per_user, low=0, high=21600)

    return await _model(
        transport,
        Channel,
        "POST",
        f"/channels/{channel_id}/messages/{message_id}/threads",
        json=_json(
            name=name,
            auto_archive_duration=auto_archive_duration,
            rate_limit_per_user=rate_limit_per_user,
        ),
        reason=reason,
    )


async def start_thread_without_message(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    name: str,
    auto_archive_duration: Literal[60, 1440, 4320, 10080] | MISSING = MISSING,
    type: ChannelType | MISSING = MISSING,
    invitable: bool | MISSING = MISSING,
    rate_limit_per_user: int | None | MISSING = MISSING,
    reason: str | None = None,
) -> Channel:
    """Creates a new thread that is not connected to an existing message.

    https://docs.discord.com/developers/resources/channel#start-thread-without-message

    Args:
        name:
            1-100 character channel name.
        auto_archive_duration:
            The thread will stop showing in the channel list after \
            `auto_archive_duration` minutes of inactivity, \
            can be set to: 60, 1440, 4320, 10080.
        type:
            The type of thread to create. Defaults to `PRIVATE_THREAD`.
        invitable:
            Whether non-moderators can add other non-moderators to a thread; \
            only available when creating a private thread.
        rate_limit_per_user:
            Amount of seconds a user has to wait \
            before sending another message (0-21600).

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `rate_limit_per_user` must be between 0 and 21600.
    """
    _check_str_len("name", name, low=1, high=100)
    _check_range("rate_limit_per_user", rate_limit_per_user, low=0, high=21600)

    return await _model(
        transport,
        Channel,
        "POST",
        f"/channels/{channel_id}/threads",
        json=_json(
            name=name,
            auto_archive_duration=auto_archive_duration,
            type=type,
            invitable=invitable,
            rate_limit_per_user=rate_limit_per_user,
        ),
        reason=reason,
    )


async def start_thread_in_forum_or_media_channel(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    name: str,
    content: str | MISSING = MISSING,
    embeds: list[Embed] | MISSING = MISSING,
    allowed_mentions: AllowedMentions | MISSING = MISSING,
    components: list[Payload] | MISSING = MISSING,
    sticker_ids: list[Snowflake] | MISSING = MISSING,
    attachments: list[AttachmentRequest] | MISSING = MISSING,
    flags: MessageFlag | MISSING = MISSING,
    auto_archive_duration: Literal[60, 1440, 4320, 10080] | MISSING = MISSING,
    rate_limit_per_user: int | MISSING = MISSING,
    applied_tags: list[Snowflake] | MISSING = MISSING,
    files: dict[str, File] | MISSING = MISSING,
    reason: str | None = None,
) -> Channel:
    """Create a thread in a forum or media channel.

    https://docs.discord.com/developers/resources/channel#start-thread-in-forum-or-media-channel

    Args:
        name:
            Thread name (1-100 characters).
        content:
            Message text content.
        embeds:
            Embeds to include in the message.
        allowed_mentions:
            Allowed mentions for the message.
        components:
            Message components. Raw payload dicts for now.
        sticker_ids:
            IDs of up to 3 stickers to send.
        attachments:
            Attachment metadata for uploaded files.
        flags:
            Message flags. Only `SUPPRESS_EMBEDS`, `SUPPRESS_NOTIFICATIONS`,
            and `IS_COMPONENTS_V2` are allowed.
        auto_archive_duration:
            Auto-archive duration in minutes.
        rate_limit_per_user:
            Slowmode in seconds (0-21600).
        applied_tags:
            Tag IDs to apply to the thread.
        files:
            Files to upload with the message.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `rate_limit_per_user` must be between 0 and 21600.
            - `flags` can only include `SUPPRESS_EMBEDS`, \
            `SUPPRESS_NOTIFICATIONS`, and `IS_COMPONENTS_V2`
            - message must include at least one of 'content', 'embeds', \
            'sticker_ids', 'components', or 'files'
    """
    _check_str_len("name", name, low=1, high=100)
    _check_range("rate_limit_per_user", rate_limit_per_user, low=0, high=21600)

    allowed_flags = (
        MessageFlag.SUPPRESS_EMBEDS
        | MessageFlag.SUPPRESS_NOTIFICATIONS
        | MessageFlag.IS_COMPONENTS_V2
    )
    if flags is not MISSING and flags & ~allowed_flags:
        raise ValueError(
            "'flags' can only include 'SUPPRESS_EMBEDS', "
            "'SUPPRESS_NOTIFICATIONS', and 'IS_COMPONENTS_V2'"
        )

    message = _json(
        content=content,
        embeds=embeds,
        allowed_mentions=allowed_mentions,
        components=components,
        sticker_ids=sticker_ids,
        attachments=attachments,
        flags=flags,
    )
    if message is MISSING and files is MISSING:
        raise ValueError(
            "message must include at least one of 'content', 'embeds', "
            "'sticker_ids', 'components', or 'files'"
        )

    json = _json(
        name=name,
        auto_archive_duration=auto_archive_duration,
        rate_limit_per_user=rate_limit_per_user,
        message=message,
        applied_tags=applied_tags,
    )
    kwargs: dict[str, Any] = {
        "json": json,
        "reason": reason,
    }
    if files is not MISSING:
        kwargs["files"] = files

    return await _model(
        transport,
        Channel,
        "POST",
        f"/channels/{channel_id}/threads",
        **kwargs,
    )


async def join_thread(
    transport: Transport, channel_id: int | Snowflake
) -> None:
    """Adds the current user to a thread.

    https://docs.discord.com/developers/resources/channel#join-thread
    """
    await _request(
        transport, "PUT", f"/channels/{channel_id}/thread-members/@me"
    )


async def leave_thread(
    transport: Transport, channel_id: int | Snowflake
) -> None:
    """Removes the current user from a thread.

    https://docs.discord.com/developers/resources/channel#leave-thread
    """
    await _request(
        transport, "DELETE", f"/channels/{channel_id}/thread-members/@me"
    )


async def add_thread_member(
    transport: Transport, channel_id: int | Snowflake, user_id: int | Snowflake
) -> None:
    """Adds another member to a thread.

    https://docs.discord.com/developers/resources/channel#add-thread-member
    """
    await _request(
        transport, "PUT", f"/channels/{channel_id}/thread-members/{user_id}"
    )


async def remove_thread_member(
    transport: Transport, channel_id: int | Snowflake, user_id: int | Snowflake
) -> None:
    """Removes another member from a thread.

    https://docs.discord.com/developers/resources/channel#remove-thread-member
    """
    await _request(
        transport, "DELETE", f"/channels/{channel_id}/thread-members/{user_id}"
    )


async def get_thread_member(
    transport: Transport,
    channel_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    with_member: bool | MISSING = MISSING,
) -> ThreadMember:
    """Get a member in a thread.

    https://docs.discord.com/developers/resources/channel#get-thread-member

    Args:
        with_member:
            Whether the return object should have the `member` field.
    """
    return await _model(
        transport,
        ThreadMember,
        "GET",
        f"/channels/{channel_id}/thread-members/{user_id}",
        params=_json(with_member=with_member),
    )


async def list_thread_members(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    with_member: bool | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> list[ThreadMember]:
    """Get members in the thread.

    https://docs.discord.com/developers/resources/channel#list-thread-members

    Args:
        with_member:
            Whether to include the `member` field for each result.
        after:
            Get thread members after this user ID.
        limit:
            Max number of thread members to return (1-100). Defaults to 100.

    Raises:
        ValueError:
            `limit` must be between 1 and 100.
    """
    _check_range("limit", limit, low=1, high=100)

    return await _models(
        transport,
        ThreadMember,
        "GET",
        f"/channels/{channel_id}/thread-members",
        params=_json(with_member=with_member, after=after, limit=limit),
    )


async def _list_threads(
    transport: Transport, path: str, **kwargs: Any
) -> ThreadList:
    return await _model(
        transport, ThreadList, "GET", path, params=_json(**kwargs)
    )


async def list_public_archived_threads(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    before: datetime | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> ThreadList:
    """List public archived threads in the channel.

    Threads are ordered by `archive_timestamp`, in descending order.

    https://docs.discord.com/developers/resources/channel#list-public-archived-threads

    Args:
        before:
            Returns threads archived before this timestamp.
        limit:
            Optional maximum number of threads to return.
    """
    return await _list_threads(
        transport,
        f"/channels/{channel_id}/threads/archived/public",
        before=before,
        limit=limit,
    )


async def list_private_archived_threads(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    before: datetime | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> ThreadList:
    """List private archived threads in the channel.

    Threads are ordered by `archive_timestamp`, in descending order.

    https://docs.discord.com/developers/resources/channel#list-private-archived-threads

    Args:
        before:
            Returns threads archived before this timestamp.
        limit:
            Optional maximum number of threads to return.
    """
    return await _list_threads(
        transport,
        f"/channels/{channel_id}/threads/archived/private",
        before=before,
        limit=limit,
    )


async def list_joined_private_archived_threads(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    before: int | Snowflake | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> ThreadList:
    """List joined private archived threads in the channel.

    Threads are ordered by their ID, in descending order.

    https://docs.discord.com/developers/resources/channel#list-joined-private-archived-threads

    Args:
        before:
            Return threads before this ID.
        limit:
            Optional maximum number of threads to return.
    """
    return await _list_threads(
        transport,
        f"/channels/{channel_id}/users/@me/threads/archived/private",
        before=before,
        limit=limit,
    )


async def list_guild_emojis(
    transport: Transport, guild_id: int | Snowflake
) -> list[Emoji]:
    """List all custom emojis from the guild.

    https://docs.discord.com/developers/resources/emoji#list-guild-emojis
    """
    return await _models(transport, Emoji, "GET", f"/guilds/{guild_id}/emojis")


async def get_guild_emoji(
    transport: Transport, guild_id: int | Snowflake, emoji_id: int | Snowflake
) -> Emoji:
    """Get a custom emoji from the guild.

    https://docs.discord.com/developers/resources/emoji#get-guild-emoji
    """
    return await _model(
        transport, Emoji, "GET", f"/guilds/{guild_id}/emojis/{emoji_id}"
    )


async def create_guild_emoji(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str,
    image: ImageData,
    roles: list[int | Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> Emoji:
    """Create a new emoji for the guild.

    https://docs.discord.com/developers/resources/emoji#create-guild-emoji

    Args:
        name:
            Name of the emoji.
        image:
            The 128x128 emoji image.
        roles:
            Roles allowed to use this emoji.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            `name` length must be between 2 and 32 characters.
    """
    _check_str_len("name", name, low=2, high=32)

    return await _model(
        transport,
        Emoji,
        "POST",
        f"/guilds/{guild_id}/emojis",
        json=_json(name=name, image=image, roles=roles),
        reason=reason,
    )


async def modify_guild_emoji(
    transport: Transport,
    guild_id: int | Snowflake,
    emoji_id: int | Snowflake,
    *,
    name: str | MISSING = MISSING,
    roles: list[int | Snowflake] | None | MISSING = MISSING,
    reason: str | None = None,
) -> Emoji:
    """Modify the given emoji.

    https://docs.discord.com/developers/resources/emoji#modify-guild-emoji

    Args:
        name:
            Name of the emoji.
        roles:
            Roles allowed to use this emoji.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            - `name` length must be between 2 and 32 characters.
            - Either `name` or `roles` must be specified.
    """
    if name is MISSING and roles is MISSING:
        raise ValueError("either 'name' or 'roles' must be specified")

    _check_str_len("name", name, low=2, high=32)

    return await _model(
        transport,
        Emoji,
        "PATCH",
        f"/guilds/{guild_id}/emojis/{emoji_id}",
        json=_json(name=name, roles=roles),
        reason=reason,
    )


async def delete_guild_emoji(
    transport: Transport,
    guild_id: int | Snowflake,
    emoji_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Delete the given emoji.

    https://docs.discord.com/developers/resources/emoji#delete-guild-emoji

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/emojis/{emoji_id}",
        reason=reason,
    )


async def list_application_emojis(
    transport: Transport, application_id: int | Snowflake
) -> list[Emoji]:
    """Get all application owned emoji.

    https://docs.discord.com/developers/resources/emoji#list-application-emojis
    """
    resp = await _request_dict(
        transport, "GET", f"/applications/{application_id}/emojis"
    )
    return [Emoji._from_payload(item) for item in resp["items"]]


async def get_application_emoji(
    transport: Transport,
    application_id: int | Snowflake,
    emoji_id: int | Snowflake,
) -> Emoji:
    """Get an application owned emoji.

    https://docs.discord.com/developers/resources/emoji#get-application-emoji
    """
    return await _model(
        transport,
        Emoji,
        "GET",
        f"/applications/{application_id}/emojis/{emoji_id}",
    )


async def create_application_emoji(
    transport: Transport,
    application_id: int | Snowflake,
    *,
    name: str,
    image: ImageData,
) -> Emoji:
    """Create a new application emoji.

    https://docs.discord.com/developers/resources/emoji#create-application-emoji

    Args:
        name:
            The emoji name.
        image:
            Image of the emoji.

    Raises:
        ValueError:
            `name` length must be between 2 and 32.
    """
    _check_str_len("name", name, low=2, high=32)

    return await _model(
        transport,
        Emoji,
        "POST",
        f"/applications/{application_id}/emojis",
        json=_json(name=name, image=image),
    )


async def modify_application_emoji(
    transport: Transport,
    application_id: int | Snowflake,
    emoji_id: int | Snowflake,
    *,
    name: str,
) -> Emoji:
    """Modify an application emoji.

    https://docs.discord.com/developers/resources/emoji#modify-application-emoji

    Args:
        name:
            The emoji name.

    Raises:
        ValueError:
            `name` length must be between 2 and 32.
    """
    _check_str_len("name", name, low=2, high=32)

    return await _model(
        transport,
        Emoji,
        "PATCH",
        f"/applications/{application_id}/emojis/{emoji_id}",
        json=_json(name=name),
    )


async def delete_application_emoji(
    transport: Transport,
    application_id: int | Snowflake,
    emoji_id: int | Snowflake,
) -> None:
    """Delete an application emoji.

    https://docs.discord.com/developers/resources/emoji#modify-application-emoji
    """
    await _request(
        transport,
        "DELETE",
        f"/applications/{application_id}/emojis/{emoji_id}",
    )


async def list_entitlements(
    transport: Transport,
    application_id: int | Snowflake,
    *,
    user_id: int | Snowflake | MISSING = MISSING,
    sku_ids: list[int | Snowflake] | MISSING = MISSING,
    before: int | Snowflake | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
    limit: int | MISSING = MISSING,
    guild_id: int | Snowflake | MISSING = MISSING,
    exclude_ended: bool | MISSING = MISSING,
    exclude_deleted: bool | MISSING = MISSING,
) -> list[Entitlement]:
    """Returns all entitlements for a given app, active and expired.

    https://docs.discord.com/developers/resources/entitlement#list-entitlements

    Args:
        user_id:
            User ID to look up entitlements for.
        sku_ids:
            Optional list of SKU IDs to check entitlements for.
        before:
            Retrieve entitlements before this entitlement ID.
        after:
            Retrieve entitlements after this entitlement ID.
        limit:
            Number of entitlements to return, 1-100, default 100.
        guild_id:
            Guild ID to look up entitlements for.
        exclude_ended:
            Whether or not ended entitlements should be omitted. \
            Defaults to false, ended entitlements are included by default.
        exclude_deleted:
            Whether or not deleted entitlements should be omitted. \
            Defaults to true, deleted entitlements are not included by default.

    Raises:
        ValueError:
            `limit` must be between 1 and 100.
    """
    _check_range("limit", limit, low=1, high=100)

    parsed_sku_ids: str | MISSING = MISSING
    if sku_ids is not MISSING:
        parsed_sku_ids = ",".join([str(sku_id) for sku_id in sku_ids])

    return await _models(
        transport,
        Entitlement,
        "GET",
        f"/applications/{application_id}/entitlements",
        params=_json(
            user_id=user_id,
            sku_ids=parsed_sku_ids,
            before=before,
            after=after,
            limit=limit,
            guild_id=guild_id,
            exclude_ended=exclude_ended,
            exclude_deleted=exclude_deleted,
        ),
    )


async def get_entitlement(
    transport: Transport,
    application_id: int | Snowflake,
    entitlement_id: int | Snowflake,
) -> Entitlement:
    """Get an entitlement.

    https://docs.discord.com/developers/resources/entitlement#get-entitlement
    """
    return await _model(
        transport,
        Entitlement,
        "GET",
        f"/applications/{application_id}/entitlements/{entitlement_id}",
    )


async def consume_an_entitlement(
    transport: Transport,
    application_id: int | Snowflake,
    entitlement_id: int | Snowflake,
) -> None:
    """Consume an entitlement.

    https://docs.discord.com/developers/resources/entitlement#consume-an-entitlement
    """
    await _request(
        transport,
        "POST",
        f"/applications/{application_id}/entitlements/{entitlement_id}/consume",
    )


async def create_test_entitlement(
    transport: Transport,
    application_id: int | Snowflake,
    *,
    sku_id: str,
    owner_id: str,
    owner_type: EntitlementOwnerType,
) -> Entitlement:
    """Creates a test entitlement to a given SKU for a given guild or user.

    https://docs.discord.com/developers/resources/entitlement#create-test-entitlement

    Args:
        sku_id:
            ID of the SKU to grant the entitlement to.
        owner_id:
            ID of the guild or user to grant the entitlement to.
        owner_type:
            Entitlement owner type.
    """
    return await _model(
        transport,
        Entitlement,
        "POST",
        f"/applications/{application_id}/entitlements",
        json=_json(sku_id=sku_id, owner_id=owner_id, owner_type=owner_type),
    )


async def delete_test_entitlement(
    transport: Transport,
    application_id: int | Snowflake,
    entitlement_id: int | Snowflake,
) -> None:
    """Deletes a currently-active test entitlement.

    https://docs.discord.com/developers/resources/entitlement#delete-test-entitlement
    """
    await _request(
        transport,
        "DELETE",
        f"/applications/{application_id}/entitlements/{entitlement_id}",
    )


async def get_guild(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    with_count: bool | MISSING = MISSING,
) -> Guild:
    """Get a guild by ID.

    https://docs.discord.com/developers/resources/guild#get-guild

    Args:
        with_count:
            Whether to return approximate member and presence counts \
            for the guild. Defaults to [`False`][].
    """
    return await _model(
        transport,
        Guild,
        "GET",
        f"/guilds/{guild_id}",
        params=_json(with_count=with_count),
    )


async def get_guild_preview(
    transport: Transport, guild_id: int | Snowflake
) -> GuildPreview:
    """Get the guild preview by its ID.

    https://docs.discord.com/developers/resources/guild#get-guild-preview

    Notes:
        If the user is not in the guild, it must be discoverable.
    """
    return await _model(
        transport, GuildPreview, "GET", f"/guilds/{guild_id}/preview"
    )


async def modify_guild(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str | MISSING = MISSING,
    region: str | None | MISSING = MISSING,
    verification_level: VerificationLevel | None | MISSING = MISSING,
    default_message_notifications: DefaultMessageNotificationLevel
    | None
    | MISSING = MISSING,
    explicit_content_filter: ExplicitContentFilterLevel
    | None
    | MISSING = MISSING,
    afk_channel_id: int | Snowflake | None | MISSING = MISSING,
    afk_timeout: Literal[60, 300, 900, 1800, 3600] | MISSING = MISSING,
    icon: ImageData | None | MISSING = MISSING,
    splash: ImageData | None | MISSING = MISSING,
    discovery_splash: ImageData | None | MISSING = MISSING,
    banner: ImageData | None | MISSING = MISSING,
    system_channel_id: int | Snowflake | None | MISSING = MISSING,
    system_channel_flags: SystemChannelFlag | MISSING = MISSING,
    rules_channel_id: int | Snowflake | None | MISSING = MISSING,
    public_updates_channel_id: int | Snowflake | None | MISSING = MISSING,
    preferred_locale: Locale | None | MISSING = MISSING,
    features: list[str] | MISSING = MISSING,
    description: str | None | MISSING = MISSING,
    premium_progress_bar_enabled: bool | MISSING = MISSING,
    safety_alerts_channel_id: int | Snowflake | None | MISSING = MISSING,
    reason: str | None = None,
) -> Guild:
    """Modify a guild's settings.

    https://docs.discord.com/developers/resources/guild#modify-guild

    Args:
        name:
            Guild name.
        region:
            Guild voice region id (deprecated).
        verification_level:
            Verification level.
        default_message_notifications:
            Default message notification level.
        explicit_content_filter:
            Explicit content filter level.
        afk_channel_id:
            ID for AFK channel.
        afk_timeout:
            AFK timeout in seconds, can be set to: 60, 300, 900, 1800, 3600.
        icon:
            1024x1024 png/jpeg/gif image for the guild icon \
            (can be animated gif when the server has the `ANIMATED_ICON` \
            feature).
        splash:
            16:9 png/jpeg image for the guild splash \
            (when the server has the `INVITE_SPLASH` feature).
        discovery_splash:
            16:9 png/jpeg image for the guild discovery splash \
            (when the server has the `DISCOVERABLE` feature).
        banner:
            16:9 png/jpeg image for the guild banner \
            (when the server has the `BANNER` feature; \
            can be animated gif when the server has the `ANIMATED_BANNER` \
            feature)
        system_channel_id:
            The ID of the channel where guild notices such as \
            welcome messages and boost events are posted.
        system_channel_flags:
            System channel flags.
        rules_channel_id:
            The ID of the channel where Community guilds display rules \
            and/or guidelines.
        public_updates_channel_id:
            The ID of the channel where admins and moderators \
            of Community guilds receive notices from Discord.
        preferred_locale:
            The preferred locale of a Community guild used in server discovery \
            and notices from Discord; defaults to "en-US".
        features:
            Enabled guild features.
        description:
            The description for the guild.
        premium_progress_bar_enabled:
            Whether the guild's boost progress bar should be enabled.
        safety_alerts_channel_id:
            The ID of the channel where admins and moderators \
            of Community guilds receive safety alerts from Discord.
        reason:
            Audit log reason for the change.

    Raises:
        At least one keyword argument beside `reason` is required.
    """
    json = _json(
        name=name,
        region=region,
        verification_level=verification_level,
        default_message_notifications=default_message_notifications,
        explicit_content_filter=explicit_content_filter,
        afk_channel_id=afk_channel_id,
        afk_timeout=afk_timeout,
        icon=icon,
        splash=splash,
        discovery_splash=discovery_splash,
        banner=banner,
        system_channel_id=system_channel_id,
        system_channel_flags=system_channel_flags,
        rules_channel_id=rules_channel_id,
        public_updates_channel_id=public_updates_channel_id,
        preferred_locale=preferred_locale,
        features=features,
        description=description,
        premium_progress_bar_enabled=premium_progress_bar_enabled,
        safety_alerts_channel_id=safety_alerts_channel_id,
    )
    if json is MISSING:
        raise ValueError(
            "at least one keyword argument beside 'reason' is required"
        )
    return await _model(
        transport,
        Guild,
        "PATCH",
        f"/guilds/{guild_id}",
        json=json,
        reason=reason,
    )


async def get_guild_channels(
    transport: Transport, guild_id: int | Snowflake
) -> list[Channel]:
    """Get all channels from the guild. Excluding threads.

    https://docs.discord.com/developers/resources/guild#get-guild-channels
    """
    return await _models(
        transport, Channel, "GET", f"/guilds/{guild_id}/channels"
    )


async def create_guild_channel(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str,
    type: ChannelType | None | MISSING = MISSING,
    topic: str | None | MISSING = MISSING,
    bitrate: int | None | MISSING = MISSING,
    user_limit: int | None | MISSING = MISSING,
    rate_limit_per_user: int | None | MISSING = MISSING,
    position: int | None | MISSING = MISSING,
    permission_overwrites: list[Overwrite] | None | MISSING = MISSING,
    parent_id: int | Snowflake | None | MISSING = MISSING,
    nsfw: bool | None | MISSING = MISSING,
    rtc_region: str | None | MISSING = MISSING,
    video_quality_mode: VideoQualityMode | None | MISSING = MISSING,
    default_auto_archive_duration: int | None | MISSING = MISSING,
    default_reaction_emoji: DefaultReaction | None | MISSING = MISSING,
    available_tags: list[ForumTag] | None | MISSING = MISSING,
    default_sort_order: SortOrderType | None | MISSING = MISSING,
    default_forum_layout: ForumLayoutType | None | MISSING = MISSING,
    default_thread_rate_limit_per_user: int | None | MISSING = MISSING,
    flags: ChannelFlag | None | MISSING = MISSING,
    reason: str | None = None,
) -> Channel:
    """Create a new channel for the guild.

    https://docs.discord.com/developers/resources/guild#create-guild-channel

    Args:
        name:
            Channel name (1-100 characters).
        type:
            The type of channel. Defaults to `GUILD_TEXT`.
        topic:
            Channel topic (0-1024 characters).
        bitrate:
            The bitrate (in bits per second) of the voice or stage channel; \
            min 8000.
        user_limit:
            The user limit of the voice channel	Voice.
        rate_limit_per_user:
            Amount of seconds a user has to wait before sending another \
            message (0-21600). Bots, as well as users with the permission \
            `BYPASS_SLOWMODE`, are unaffected.
        position:
            Sorting position of the channel \
            (channels with the same position are sorted by id).
        permission_overwrites:
            The channel's permission overwrites.
        parent_id:
            ID of the parent category for a channel.
        nsfw:
            Whether the channel is age-restricted.
        rtc_region:
            Channel voice region ID of the voice or stage channel, \
            automatic when set to [`None`][].
        video_quality_mode:
            The camera video quality mode of the voice channel.
        default_auto_archive_duration:
            The default duration that the clients use (not the API) \
            for newly created threads in the channel, in minutes, \
            to automatically archive the thread after recent activity.
        default_reaction_emoji:
            Emoji to show in the add reaction button on a thread in a \
            `GUILD_FORUM` or a `GUILD_MEDIA` channel.
        available_tags:
            Set of tags that can be used in a `GUILD_FORUM` or \
            a `GUILD_MEDIA` channel.
        default_sort_order:
            The default sort order type used to order posts in \
            `GUILD_FORUM` and `GUILD_MEDIA` channels.
        default_forum_layout:
            The default forum layout view used to display posts \
            in `GUILD_FORUM` channels.
        default_thread_rate_limit_per_user:
            The initial `rate_limit_per_user` to set on newly created threads \
            in a channel. This field is copied to the thread at creation time \
            and does not live update.
        flags:
            Channel flags combined as a bitfield.
        reason:
            Audit log reason for the action.

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `topic` length must be between 0 and 1024.
            - `bitrate` must be at least 8000.
            - `rate_limit_per_user` must be between 0 and 21600.
    """
    _check_str_len("name", name, low=1, high=100)

    allowed: tuple[str, ...] = (
        "name",
        "type",
        "position",
        "permission_overwrites",
    )

    channel_type = ChannelType.GUILD_TEXT if type in (None, MISSING) else type
    match channel_type:
        case ChannelType.GUILD_TEXT | ChannelType.GUILD_ANNOUNCEMENT:
            allowed = (
                *allowed,
                "topic",
                "parent_id",
                "nsfw",
                "default_auto_archive_duration",
                "default_thread_rate_limit_per_user",
                "flags",
            )
            if channel_type == ChannelType.GUILD_TEXT:
                allowed = (*allowed, "rate_limit_per_user")
        case ChannelType.GUILD_VOICE | ChannelType.GUILD_STAGE_VOICE:
            allowed = (
                *allowed,
                "bitrate",
                "user_limit",
                "rate_limit_per_user",
                "parent_id",
                "nsfw",
                "rtc_region",
                "video_quality_mode",
            )
            if channel_type == ChannelType.GUILD_VOICE:
                allowed = (*allowed, "flags")
        case ChannelType.GUILD_FORUM | ChannelType.GUILD_MEDIA:
            allowed = (
                *allowed,
                "topic",
                "rate_limit_per_user",
                "parent_id",
                "default_auto_archive_duration",
                "default_reaction_emoji",
                "available_tags",
                "default_sort_order",
                "default_thread_rate_limit_per_user",
                "flags",
            )
            if channel_type == ChannelType.GUILD_FORUM:
                allowed = (
                    *allowed,
                    "nsfw",
                    "default_forum_layout",
                )

    if "topic" in allowed:
        _check_str_len("topic", topic, low=0, high=1024)

    if (
        "bitrate" in allowed
        and bitrate is not None
        and bitrate is not MISSING
        and bitrate < 8000
    ):
        raise ValueError("'bitrate' must be at least 8000")

    if "rate_limit_per_user" in allowed:
        _check_range(
            "rate_limit_per_user", rate_limit_per_user, low=0, high=21600
        )

    payload = {
        "name": name,
        "type": type,
        "topic": topic,
        "bitrate": bitrate,
        "user_limit": user_limit,
        "rate_limit_per_user": rate_limit_per_user,
        "position": position,
        "permission_overwrites": permission_overwrites,
        "parent_id": parent_id,
        "nsfw": nsfw,
        "rtc_region": rtc_region,
        "video_quality_mode": video_quality_mode,
        "default_auto_archive_duration": default_auto_archive_duration,
        "default_reaction_emoji": default_reaction_emoji,
        "available_tags": available_tags,
        "default_sort_order": default_sort_order,
        "default_forum_layout": default_forum_layout,
        "default_thread_rate_limit_per_user": (
            default_thread_rate_limit_per_user
        ),
        "flags": flags,
    }
    return await _model(
        transport,
        Channel,
        "POST",
        f"/guilds/{guild_id}/channels",
        json=_json(**{key: payload[key] for key in allowed}),
        reason=reason,
    )


async def modify_guild_channel_positions(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    positions: list[ChannelPosition],
    reason: str | None = None,
) -> None:
    """Move a set of guild channel positions.

    https://docs.discord.com/developers/resources/guild#modify-guild-channel-positions

    Args:
        positions:
            Channel positions objects to move.
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "PATCH",
        f"/guilds/{guild_id}/channels",
        json=[
            _json(
                id=p.id,
                position=p.position,
                lock_permissions=p.lock_permissions,
                parent_id=p.parent_id,
            )
            for p in positions
        ],
        reason=reason,
    )


async def list_active_guild_threads(
    transport: Transport,
    guild_id: int | Snowflake,
) -> ThreadList:
    """List all active threads in the guild, including public and private ones.

    Threads are ordered by their `id`, in descending order.

    https://docs.discord.com/developers/resources/guild#list-active-guild-threads
    """
    return await _list_threads(transport, f"/guilds/{guild_id}/threads/active")


async def get_guild_member(
    transport: Transport, guild_id: int | Snowflake, user_id: int | Snowflake
) -> GuildMember:
    """Get the guild member object for the specified user.

    https://docs.discord.com/developers/resources/guild#get-guild-member
    """
    return await _model(
        transport, GuildMember, "GET", f"/guilds/{guild_id}/members/{user_id}"
    )


async def list_guild_members(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    limit: int | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
) -> list[GuildMember]:
    """Get a list of guild member that are members of the guild.

    https://docs.discord.com/developers/resources/guild#list-guild-members

    Args:
        limit:
            Max number of members to return (1-1000). Defaults to 1.
        after:
            The highest user ID in the previous page. Defaults to 0.

    Raises:
        ValueError:
            `limit` must be between 1 and 1000.
    """
    _check_range("limit", limit, low=1, high=1000)

    return await _models(
        transport,
        GuildMember,
        "GET",
        f"/guilds/{guild_id}/members",
        params=_json(limit=limit, after=after),
    )


async def search_guild_members(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    query: str,
    limit: int | MISSING = MISSING,
) -> list[GuildMember]:
    """Get a list of guild member objects whose username or nickname starts \
    with a provided string.

    https://docs.discord.com/developers/resources/guild#search-guild-members

    Args:
        query:
            Query string to match username(s) and nickname(s) against.
        limit:
            Max number of members to return (1-1000). Defaults to 1.

    Raises:
        ValueError:
            `limit` must be between 1 and 1000.
    """
    _check_range("limit", limit, low=1, high=1000)

    return await _models(
        transport,
        GuildMember,
        "GET",
        f"/guilds/{guild_id}/members/search",
        params=_json(query=query, limit=limit),
    )


async def get_guild_member_permissions(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
) -> Permission:
    """Get the member's computed guild permissions, \
    combining their roles with `@everyone`.

    https://docs.discord.com/developers/resources/guild#get-guild-member-permissions
    """
    resp = await _request_dict(
        transport, "GET", f"/guilds/{guild_id}/permissions/member/{user_id}"
    )
    return Permission(int(resp["permissions"]))


# SAFETY: Discord please remove this `guilds.join` scope
async def add_guild_member(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    access_token: str,
    nick: str | MISSING = MISSING,
    roles: list[int | Snowflake] | MISSING = MISSING,
    mute: bool | MISSING = MISSING,
    deaf: bool | MISSING = MISSING,
) -> GuildMember | None:
    """Adds a user to the guild, provided you have a valid oauth2 access token \
    for the user with the guilds.join scope.

    https://docs.discord.com/developers/resources/guild#add-guild-member

    Args:
        access_token:
            An oauth2 access token granted with the `guilds.join` \
            to the bot's application for the user you want to add to the guild.
        nick:
            Value to set user's nickname to.
        roles:
            List of role IDs the member is assigned.
        mute:
            Whether the user is muted in voice channels.
        deaf:
            Whether the user is deafened in voice channels.
    """
    resp = await _request(
        transport,
        "PUT",
        f"/guilds/{guild_id}/members/{user_id}",
        json=_json(
            access_token=access_token,
            nick=nick,
            roles=roles,
            mute=mute,
            deaf=deaf,
        ),
    )
    if isinstance(resp, dict):
        return GuildMember._from_payload(resp)
    return None


async def modify_guild_member(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    nick: str | None | MISSING = MISSING,
    roles: list[int | Snowflake] | None | MISSING = MISSING,
    mute: bool | None | MISSING = MISSING,
    deaf: bool | None | MISSING = MISSING,
    channel_id: int | Snowflake | None | MISSING = MISSING,
    communication_disabled_until: datetime | None | MISSING = MISSING,
    flags: GuildMemberFlag | None | MISSING = MISSING,
    reason: str | None = None,
) -> GuildMember:
    """Modify attributes of a guild member.

    https://docs.discord.com/developers/resources/guild#modify-guild-member

    Args:
        nick:
            Value to set user's nickname to.
        roles:
            List of role IDs the member is assigned.
        mute:
            Whether the user is muted in voice channels. \
            Will throw a 400 error if the user is not in a voice channel.
        deaf:
            Whether the user is deafened in voice channels. \
            Will throw a 400 error if the user is not in a voice channel.
        channel_id:
            ID of channel to move user to (if they are connected to voice).
        communication_disabled_until:
            When the user's timeout will expire and the user will be able \
            to communicate in the guild again (up to 28 days in the future), \
            set to [`None`][] to remove timeout. \
            Will throw a 403 error if the user has the `ADMINISTRATOR` \
            permission or is the owner of the guild.
        flags:
            Guild member flags.
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport,
        GuildMember,
        "PATCH",
        f"/guilds/{guild_id}/members/{user_id}",
        json=_json(
            nick=nick,
            roles=roles,
            mute=mute,
            deaf=deaf,
            channel_id=channel_id,
            communication_disabled_until=communication_disabled_until,
            flags=flags,
        ),
        reason=reason,
    )


async def modify_current_member(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    nick: str | None | MISSING = MISSING,
    banner: ImageData | None | MISSING = MISSING,
    avatar: ImageData | None | MISSING = MISSING,
    bio: str | None | MISSING = MISSING,
    reason: str | None = None,
) -> GuildMember:
    """Modify the current member in a guild.

    https://docs.discord.com/developers/resources/guild#modify-current-member

    Args:
        nick:
            Value to set user's nickname to.
        banner:
            Banner image.
        avatar:
            Avatar image.
        bio:
            Guild member bio.
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport,
        GuildMember,
        "PATCH",
        f"/guilds/{guild_id}/members/@me",
        json=_json(nick=nick, banner=banner, avatar=avatar, bio=bio),
        reason=reason,
    )


async def add_guild_member_role(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    role_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Adds a role to a guild member.

    https://docs.discord.com/developers/resources/guild#add-guild-member-role

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "PUT",
        f"/guilds/{guild_id}/members/{user_id}/roles/{role_id}",
        reason=reason,
    )


async def remove_guild_member_role(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    role_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Removes a role from a guild member.

    https://docs.discord.com/developers/resources/guild#remove-guild-member-role

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/members/{user_id}/roles/{role_id}",
        reason=reason,
    )


async def remove_guild_member(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Remove a member from a guild.

    https://docs.discord.com/developers/resources/guild#remove-guild-member
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/members/{user_id}",
        reason=reason,
    )


async def get_guild_bans(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    limit: int | MISSING = MISSING,
    before: int | Snowflake | None | MISSING = MISSING,
    after: int | Snowflake | None | MISSING = MISSING,
) -> list[Ban]:
    """Get a list of bans for the users banned from this guild.

    https://docs.discord.com/developers/resources/guild#get-guild-bans

    Args:
        limit:
            Number of users to return (up to maximum 1000). Defaults to 1000.
        before:
            Consider only users before given user ID. Defaults to [`None`][].
        after:
            Consider only users after given user ID. Defaults to [`None`][].
    """
    return await _models(
        transport,
        Ban,
        "GET",
        f"/guilds/{guild_id}/bans",
        params=_json(limit=limit, before=before, after=after),
    )


async def get_guild_ban(
    transport: Transport, guild_id: int | Snowflake, user_id: int | Snowflake
) -> Ban:
    """Get a ban for the given user.

    https://docs.discord.com/developers/resources/guild#get-guild-ban
    """
    return await _model(
        transport, Ban, "GET", f"/guilds/{guild_id}/bans/{user_id}"
    )


async def create_guild_ban(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    delete_message_days: int | MISSING = MISSING,
    delete_message_seconds: int | MISSING = MISSING,
    reason: str | None = None,
) -> None:
    """Create a guild ban, and optionally delete previous messages \
    sent by the banned user.

    https://docs.discord.com/developers/resources/guild#create-guild-ban

    Args:
        delete_message_days:
            Number of days to delete messages for (0-7) (deprecated). \
            Defaults to 0.
        delete_message_seconds:
            Number of seconds to delete messages for, \
            between 0 and 604800 (7 days). Defaults to 0.

    Raises:
        ValueError:
            - `delete_message_days` must be between 0 and 7.
            - `delete_message_seconds` must be between 0 and 604800.
    """
    if delete_message_days is not MISSING:
        warnings.warn(
            "'delete_message_days' is deprecated, "
            "please use 'delete_message_seconds'",
            stacklevel=2,
        )
        _check_range("delete_message_days", delete_message_days, low=0, high=7)

    _check_range(
        "delete_message_seconds", delete_message_seconds, low=0, high=604800
    )

    await _request(
        transport,
        "PUT",
        f"/guilds/{guild_id}/bans/{user_id}",
        json=_json(
            delete_message_days=delete_message_days,
            delete_message_seconds=delete_message_seconds,
        ),
        reason=reason,
    )


async def remove_guild_ban(
    transport: Transport,
    guild_id: int | Snowflake,
    user_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Remove the ban for a user.

    https://docs.discord.com/developers/resources/guild#remove-guild-ban

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport, "DELETE", f"/guilds/{guild_id}/bans/{user_id}", reason=reason
    )


async def bulk_guild_ban(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    user_ids: list[int | Snowflake],
    delete_message_seconds: int | MISSING = MISSING,
    reason: str | None = None,
) -> BulkBanResult:
    """Ban up to 200 users from a guild, and optionally delete previous \
    messages sent by the banned users.

    https://docs.discord.com/developers/resources/guild#bulk-guild-ban

    Args:
        user_ids:
            List of user ids to ban (max 200).
        delete_message_seconds:
            Number of seconds to delete messages for, between 0 and 604800 \
            (7 days). Defaults to 0.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            - Cannot ban more than 200 users.
            - `delete_message_seconds` must be between 0 and 604800.
    """
    if len(user_ids) > 200:
        raise ValueError("Cannot ban more than 200 users.")

    _check_range(
        "delete_message_seconds", delete_message_seconds, low=0, high=604800
    )

    return await _model(
        transport,
        BulkBanResult,
        "POST",
        f"/guilds/{guild_id}/bulk-ban",
        json=_json(
            user_ids=user_ids, delete_message_seconds=delete_message_seconds
        ),
        reason=reason,
    )


async def get_guild_roles(
    transport: Transport, guild_id: int | Snowflake
) -> list[Role]:
    """Get all roles in the guild.

    https://docs.discord.com/developers/resources/guild#get-guild-roles
    """
    return await _models(transport, Role, "GET", f"/guilds/{guild_id}/roles")


async def get_guild_role(
    transport: Transport, guild_id: int | Snowflake, role_id: int | Snowflake
) -> Role:
    """Get a specific role in the guild.

    https://docs.discord.com/developers/resources/guild#get-guild-role
    """
    return await _model(
        transport, Role, "GET", f"/guilds/{guild_id}/roles/{role_id}"
    )


async def get_guild_role_permissions(
    transport: Transport, guild_id: int | Snowflake, role_id: int | Snowflake
) -> Permission:
    """Get the combined guild permissions of the specified role and `@everyone`.

    This calculation does not include other roles or member-specific \
    restrictions.

    https://docs.discord.com/developers/resources/guild#get-guild-role-permissions
    """
    resp = await _request_dict(
        transport, "GET", f"/guilds/{guild_id}/permissions/role/{role_id}"
    )
    return Permission(int(resp["permissions"]))


async def get_guild_role_member_counts(
    transport: Transport, guild_id: int | Snowflake
) -> dict[Snowflake, int]:
    """Get a map of role IDs to the number of members with the role. \

    Does not include the `@everyone` role.

    https://docs.discord.com/developers/resources/guild#get-guild-role-member-counts
    """
    resp = await _request_dict(
        transport, "GET", f"/guilds/{guild_id}/roles/member-counts"
    )
    # NOTE: Discord returns dict[str, int]
    return {Snowflake(k): v for k, v in resp.items()}


async def create_guild_role(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str | MISSING = MISSING,
    permissions: int | Permission | MISSING = MISSING,
    colors: RoleColors | MISSING = MISSING,
    hoist: bool | MISSING = MISSING,
    icon: ImageData | None | MISSING = MISSING,
    unicode_emoji: str | None | MISSING = MISSING,
    mentionable: bool | MISSING = MISSING,
    reason: str | None = None,
) -> Role:
    """Create a new role for the guild.

    https://docs.discord.com/developers/resources/guild#create-guild-role

    Args:
        name:
            Name of the role, max 100 characters. Defaults to "new role".
        permissions:
            Bitwise value of the enabled/disabled permissions. \
            Defaults to `@everyone` permissions in guild.
        colors:
            The role's colors. Defaults to 0, None, None.
        hoist:
            Whether the role should be displayed separately in the sidebar. \
            Defaults to False.
        icon:
            The role's icon image (if the guild has the `ROLE_ICONS` feature).
        unicode_emoji:
            The role's unicode emoji as a standard emoji \
            (if the guild has the `ROLE_ICONS` feature).
        mentionable:
            Whether the role should be mentionable. Defaults to False.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            `name` length must be between 1 and 100.
    """
    _check_str_len("name", name, low=1, high=100)

    return await _model(
        transport,
        Role,
        "POST",
        f"/guilds/{guild_id}/roles",
        json=_json(
            name=name,
            permissions=permissions,
            colors=colors,
            hoist=hoist,
            icon=icon,
            unicode_emoji=unicode_emoji,
            mentionable=mentionable,
        ),
        reason=reason,
    )


async def modify_guild_role_positions(
    transport: Transport,
    guild_id: int | Snowflake,
    positions: list[RolePosition],
    reason: str | None = None,
) -> list[Role]:
    """Modify the positions of a set of roles for the guild.

    https://docs.discord.com/developers/resources/guild#modify-guild-role-positions

    Args:
        positions:
            The list of roles to modify their positions.
        reason:
            Audit log reason for this action.
    """
    return await _models(
        transport,
        Role,
        "PATCH",
        f"/guilds/{guild_id}/roles",
        json=[_json(id=p.id, position=p.position) for p in positions],
        reason=reason,
    )


async def modify_guild_role(
    transport: Transport,
    guild_id: int | Snowflake,
    role_id: int | Snowflake,
    *,
    name: str | None | MISSING = MISSING,
    permissions: int | Permission | None | MISSING = MISSING,
    colors: RoleColors | None | MISSING = MISSING,
    hoist: bool | None | MISSING = MISSING,
    icon: ImageData | None | MISSING = MISSING,
    unicode_emoji: str | None | MISSING = MISSING,
    mentionable: bool | None | MISSING = MISSING,
    reason: str | None = None,
) -> Role:
    """Modify a guild role.

    https://docs.discord.com/developers/resources/guild#modify-guild-role

    Args:
        name:
            Name of the role, max 100 characters.
        permissions:
            bitwise value of the enabled/disabled permissions.
        colors:
            The role's colors.
        hoist:
            Whether the role should be displayed separately in the sidebar.
        icon:
            The role's icon image (if the guild has the `ROLE_ICONS` feature).
        unicode_emoji:
            The role's unicode emoji as a standard emoji \
            (if the guild has the `ROLE_ICONS` feature).
        mentionable:
            Whether the role should be mentionable.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            `name` length must be between 1 and 100.
    """
    _check_str_len("name", name, low=1, high=100)

    return await _model(
        transport,
        Role,
        "PATCH",
        f"/guilds/{guild_id}/roles/{role_id}",
        json=_json(
            name=name,
            permissions=permissions,
            colors=colors,
            hoist=hoist,
            icon=icon,
            unicode_emoji=unicode_emoji,
            mentionable=mentionable,
        ),
        reason=reason,
    )


async def delete_guild_role(
    transport: Transport,
    guild_id: int | Snowflake,
    role_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Delete a guild role.

    https://docs.discord.com/developers/resources/guild#delete-guild-role

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/roles/{role_id}",
        reason=reason,
    )


async def get_guild_prune_count(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    days: int | MISSING = MISSING,
    include_roles: list[int | Snowflake] | MISSING = MISSING,
) -> int:
    """Get guild prune count.

    Returns:
        The number of members that would be removed in a prune operation.

    Args:
        days:
            Number of days to count prune for (1-30). Defaults to 7.
        include_roles:
            List of role IDs to include.

    Raises:
        ValueError:
            `days` must be between 1 and 30.
    """
    _check_range("days", days, low=1, high=30)

    roles: str | MISSING = MISSING
    if include_roles is not MISSING:
        roles = ",".join(str(r) for r in include_roles)

    resp = await _request_dict(
        transport,
        "GET",
        f"/guilds/{guild_id}/prune",
        params=_json(days=days, include_roles=roles),
    )
    return int(resp["pruned"])


async def begin_guild_prune(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    days: int | MISSING = MISSING,
    compute_prune_count: bool | MISSING = MISSING,
    include_roles: list[int | Snowflake] | MISSING = MISSING,
    reason: str | None = None,
) -> int | None:
    """Begin a prune operation.

    Returns:
        Number of pruned members if `compute_prune_count` is [`True`][].

    Args:
        days:
            Number of days to prune (1-30). Defaults to 7.
        compute_prune_count:
            Whether prune result is returned, discouraged for large guilds. \
            Defaults to [`True`][].
        include_roles:
            Role(s) to include.

    Raises:
        ValueError:
            `days` must be between 1 and 30.
    """
    _check_range("days", days, low=1, high=30)

    resp = await _request_dict(
        transport,
        "POST",
        f"/guilds/{guild_id}/prune",
        json=_json(
            days=days,
            compute_prune_count=compute_prune_count,
            include_roles=include_roles,
        ),
        reason=reason,
    )
    return resp.get("pruned")


async def get_guild_voice_regions(
    transport: Transport, guild_id: int | Snowflake
) -> list[VoiceRegion]:
    """Get all voice regions for the guild.

    https://docs.discord.com/developers/resources/guild#get-guild-voice-regions
    """
    return await _models(
        transport, VoiceRegion, "GET", f"/guilds/{guild_id}/regions"
    )


async def get_guild_invites(
    transport: Transport, guild_id: int | Snowflake
) -> list[Invite]:
    """Get all invites from the guild.

    https://docs.discord.com/developers/resources/guild#get-guild-invites
    """
    return await _models(
        transport, Invite, "GET", f"/guilds/{guild_id}/invites"
    )


async def get_guild_integrations(
    transport: Transport, guild_id: int | Snowflake
) -> list[Integration]:
    """Get all integrations from the guild.

    https://docs.discord.com/developers/resources/guild#get-guild-integrations
    """
    return await _models(
        transport, Integration, "GET", f"/guilds/{guild_id}/integrations"
    )


async def delete_guild_integration(
    transport: Transport,
    guild_id: int | Snowflake,
    integration_id: int | Snowflake,
    *,
    reason: str | None = None,
) -> None:
    """Delete the attached integration for the guild.

    https://docs.discord.com/developers/resources/guild#delete-guild-integration

    Args:
        reason:
            Audit log reason for this action.
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/integrations/{integration_id}",
        reason=reason,
    )


async def get_guild_widget_settings(
    transport: Transport, guild_id: int | Snowflake
) -> GuildWidgetSettings:
    """Get the guild's widget settings.

    https://docs.discord.com/developers/resources/guild#get-guild-widget-settings
    """
    return await _model(
        transport, GuildWidgetSettings, "GET", f"/guilds/{guild_id}/widget"
    )


async def modify_guild_widget(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    enabled: bool,
    channel_id: int | Snowflake | None = None,
    reason: str | None = None,
) -> GuildWidgetSettings:
    """Modify the guild's widget settings.

    https://docs.discord.com/developers/resources/guild#modify-guild-widget

    Args:
        enabled:
            Whether the widget is enabled.
        channel_id:
            The widget channel id.
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport,
        GuildWidgetSettings,
        "PATCH",
        f"/guilds/{guild_id}/widget",
        json=_json(enabled=enabled, channel_id=channel_id),
        reason=reason,
    )


async def get_guild_widget(
    transport: Transport, guild_id: int | Snowflake
) -> GuildWidget:
    """Get the guild's widget.

    https://docs.discord.com/developers/resources/guild#get-guild-widget
    """
    return await _model(
        transport, GuildWidget, "GET", f"/guilds/{guild_id}/widget.json"
    )


async def get_guild_vanity_url(
    transport: Transport, guild_id: int | Snowflake
) -> Invite:
    """Get the guild vanity invite info.

    https://docs.discord.com/developers/resources/guild#get-guild-vanity-url
    """
    return await _model(
        transport, Invite, "GET", f"/guilds/{guild_id}/vanity-url"
    )


async def get_guild_widget_image(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    style: WidgetStyle | MISSING = MISSING,
) -> bytes:
    """Get a PNG image for the guild's widget.

    https://docs.discord.com/developers/resources/guild#get-guild-widget-image

    Args:
        style:
            style of the widget image returned. Defaults to `shield`.
    """
    body = await transport.request(
        "GET",
        f"/guilds/{guild_id}/widget.png",
        params=_json(style=style),
        raw=True,
    )
    if not isinstance(body, bytes):
        raise errors.HTTPError(
            status=200,
            method="GET",
            path=f"/guilds/{guild_id}/widget.png",
            body=body,
        )
    return body


async def get_guild_welcome_screen(
    transport: Transport, guild_id: int | Snowflake
) -> WelcomeScreen:
    """Get the guild's welcome screen.

    https://docs.discord.com/developers/resources/guild#get-guild-welcome-screen
    """
    return await _model(
        transport, WelcomeScreen, "GET", f"/guilds/{guild_id}/welcome-screen"
    )


async def modify_guild_welcome_screen(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    enabled: bool | MISSING = MISSING,
    welcome_channels: list[WelcomeScreenChannel] | MISSING = MISSING,
    description: str | MISSING = MISSING,
    reason: str | None = None,
) -> WelcomeScreen:
    """Modify the guild's welcome screen.

    https://docs.discord.com/developers/resources/guild#modify-guild-welcome-screen

    Args:
        enabled:
            Whether the welcome screen is enabled.
        welcome_channels:
            Channels linked in the welcome screen and their display options.
        description:
            The server description to show in the welcome screen.
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport,
        WelcomeScreen,
        "PATCH",
        f"/guilds/{guild_id}/welcome-screen",
        json=_json(
            enabled=enabled,
            welcome_channels=welcome_channels,
            description=description,
        ),
        reason=reason,
    )


async def get_guild_onboarding(
    transport: Transport, guild_id: int | Snowflake
) -> GuildOnboarding:
    """Get the guild onboarding.

    https://docs.discord.com/developers/resources/guild#get-guild-onboarding
    """
    return await _model(
        transport, GuildOnboarding, "GET", f"/guilds/{guild_id}/onboarding"
    )


async def modify_guild_onboarding(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    prompts: list[OnboardingPrompt] | MISSING = MISSING,
    default_channel_ids: list[int | Snowflake] | MISSING = MISSING,
    enabled: bool | MISSING = MISSING,
    mode: OnboardingMode | MISSING = MISSING,
    reason: str | None = None,
) -> GuildOnboarding:
    """Modify the onboarding configuration of the guild.

    https://docs.discord.com/developers/resources/guild#modify-guild-onboarding

    Args:
        prompts:
            Prompts shown during onboarding and in customize community.
        default_channel_ids:
            Channel IDs that members get opted into automatically.
        enabled:
            Whether onboarding is enabled in the guild.
        mode:
            Current mode of onboarding.
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport,
        GuildOnboarding,
        "PUT",
        f"/guilds/{guild_id}/onboarding",
        json=_json(
            prompts=prompts,
            default_channel_ids=default_channel_ids,
            enabled=enabled,
            mode=mode,
        ),
        reason=reason,
    )


async def modify_guild_incident_actions(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    invites_disabled_until: datetime | None | MISSING = MISSING,
    dms_disabled_until: datetime | None | MISSING = MISSING,
) -> IncidentsData:
    """Modify the incident actions of the guild.

    Args:
        invites_disabled_until:
            When invites will be enabled again.
        dms_disabled_until:
            When direct messages will be enabled again.
    """
    return await _model(
        transport,
        IncidentsData,
        "PUT",
        f"/guilds/{guild_id}/incident-actions",
        json=_json(
            invites_disabled_until=invites_disabled_until,
            dms_disabled_until=dms_disabled_until,
        ),
    )


async def list_scheduled_events_for_guild(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    with_user_count: bool | MISSING = MISSING,
) -> list[GuildScheduledEvent]:
    """Get all scheduled events in the guild.

    https://docs.discord.com/developers/resources/guild-scheduled-event#list-scheduled-events-for-guild

    Args:
        with_user_count:
            Include number of users subscribed to each event.
    """
    return await _models(
        transport,
        GuildScheduledEvent,
        "GET",
        f"/guilds/{guild_id}/scheduled-events",
        params=_json(with_user_count=with_user_count),
    )


async def create_guild_scheduled_event(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    channel_id: Snowflake | MISSING = MISSING,
    entity_metadata: GuildScheduledEventEntityMetadata | MISSING = MISSING,
    name: str,
    privacy_level: GuildScheduledEventPrivacyLevel,
    scheduled_start_time: datetime,
    scheduled_end_time: datetime | MISSING = MISSING,
    description: str | MISSING = MISSING,
    entity_type: GuildScheduledEventEntityType,
    image: ImageData | MISSING = MISSING,
    recurrence_rule: GuildScheduledEventRecurrenceRule | MISSING = MISSING,
    reason: str | None = None,
) -> GuildScheduledEvent:
    """Create a new scheduled event for the guild.

    https://docs.discord.com/developers/resources/guild-scheduled-event#create-guild-scheduled-event

    Args:
        channel_id:
            The channel ID of the scheduled event.
        entity_metadata:
            The entity metadata of the scheduled event.
        name:
            The name of the scheduled event.
        privacy_level:
            The privacy level of the scheduled event.
        scheduled_start_time:
            The time to schedule the scheduled event.
        scheduled_end_time:
            The time when the scheduled event is scheduled to end.
        description:
            The description of the scheduled event.
        entity_type:
            The entity type of the scheduled event.
        image:
            The cover image of the scheduled event.
        recurrence_rule:
            The definition for how often this event should recur.
        reason:
            Audit log reason for this action.

    Raises:
        ValueError:
            `entity_metadata` and `scheduled_end_time` are required when \
            `entity_type` is `EXTERNAL`.
    """
    if entity_type == GuildScheduledEventEntityType.EXTERNAL:
        if entity_metadata is MISSING:
            raise ValueError(
                "'entity_metadata' is required when 'entity_type' is 'EXTERNAL'"
            )
        if scheduled_end_time is MISSING:
            raise ValueError(
                "'scheduled_end_time' is required when 'entity_type' is "
                "'EXTERNAL'"
            )

    return await _model(
        transport,
        GuildScheduledEvent,
        "POST",
        f"/guilds/{guild_id}/scheduled-events",
        json=_json(
            channel_id=channel_id,
            entity_metadata=entity_metadata,
            name=name,
            privacy_level=privacy_level,
            scheduled_start_time=scheduled_start_time,
            scheduled_end_time=scheduled_end_time,
            description=description,
            entity_type=entity_type,
            image=image,
            recurrence_rule=recurrence_rule,
        ),
        reason=reason,
    )


async def get_guild_scheduled_event(
    transport: Transport,
    guild_id: int | Snowflake,
    guild_scheduled_event_id: int | Snowflake,
    *,
    with_user_count: bool | MISSING = MISSING,
) -> GuildScheduledEvent:
    """Get a guild scheduled event.

    https://docs.discord.com/developers/resources/guild-scheduled-event#get-guild-scheduled-event

    Args:
        with_user_count:
            Include number of users subscribed to this event.
    """
    return await _model(
        transport,
        GuildScheduledEvent,
        "GET",
        f"/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
        params=_json(with_user_count=with_user_count),
    )


async def modify_guild_scheduled_event(
    transport: Transport,
    guild_id: int | Snowflake,
    guild_scheduled_event_id: int | Snowflake,
    *,
    channel_id: int | Snowflake | None | MISSING = MISSING,
    entity_metadata: GuildScheduledEventEntityMetadata
    | None
    | MISSING = MISSING,
    name: str | MISSING = MISSING,
    privacy_level: GuildScheduledEventPrivacyLevel | MISSING = MISSING,
    scheduled_start_time: datetime | MISSING = MISSING,
    scheduled_end_time: datetime | MISSING = MISSING,
    description: str | None | MISSING = MISSING,
    entity_type: GuildScheduledEventEntityType | MISSING = MISSING,
    status: GuildScheduledEventStatus | MISSING = MISSING,
    image: ImageData | MISSING = MISSING,
    recurrence_rule: GuildScheduledEventRecurrenceRule
    | None
    | MISSING = MISSING,
    reason: str | None = None,
) -> GuildScheduledEvent:
    """Modify a guild scheduled event.

    https://docs.discord.com/developers/resources/guild-scheduled-event#modify-guild-scheduled-event

    Args:
        channel_id:
            The channel ID of the scheduled event, \
            set to [`None`][] if changing entity type to 'EXTERNAL'.
        entity_metadata:
            The entity metadata of the scheduled event.
        name:
            The name of the scheduled event.
        privacy_level:
            The privacy level of the scheduled event.
        scheduled_start_time:
            The time to schedule the scheduled event.
        scheduled_end_time:
            The time when the scheduled event is scheduled to end.
        description:
            The description of the scheduled event.
        entity_type:
            The entity type of the scheduled event.
        status:
            The status of the scheduled event.
        image:
            The cover image of the scheduled event.
        recurrence_rule:
            The definition for how often this event should recur.
        reason:
            Audit log reason for this action.

    Notes:
        When changing `entity_type` to `EXTERNAL`, this forces `channel_id`
        to `None`. Other EXTERNAL-only fields are validated by Discord.
    """
    if entity_type == GuildScheduledEventEntityType.EXTERNAL:
        channel_id = None

    return await _model(
        transport,
        GuildScheduledEvent,
        "PATCH",
        f"/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
        json=_json(
            channel_id=channel_id,
            entity_metadata=entity_metadata,
            name=name,
            privacy_level=privacy_level,
            scheduled_start_time=scheduled_start_time,
            scheduled_end_time=scheduled_end_time,
            description=description,
            entity_type=entity_type,
            status=status,
            image=image,
            recurrence_rule=recurrence_rule,
        ),
        reason=reason,
    )


async def delete_guild_scheduled_event(
    transport: Transport,
    guild_id: int | Snowflake,
    guild_scheduled_event_id: int | Snowflake,
) -> None:
    """Delete a guild scheduled event.

    https://docs.discord.com/developers/resources/guild-scheduled-event#delete-guild-scheduled-event
    """
    await _request(
        transport,
        "DELETE",
        f"/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
    )


async def get_guild_scheduled_event_users(
    transport: Transport,
    guild_id: int | Snowflake,
    guild_scheduled_event_id: int | Snowflake,
    *,
    limit: int | MISSING = MISSING,
    with_member: bool | MISSING = MISSING,
    before: int | Snowflake | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
) -> list[GuildScheduledEventUser]:
    """Get a list of guild scheduled event users subscribed to a guild \
    scheduled event.

    https://docs.discord.com/developers/resources/guild-scheduled-event#get-guild-scheduled-event-users

    Args:
        limit:
            Number of users to return (up to maximum 100). Defaults to 100.
        with_member:
            Include guild member data if it exists. Defaults to False.
        before:
            Consider only users before given user id. Defaults to None.
        after:
            Consider only users after given user id. Defaults to None.

    Notes:
        If both `before` and `after` are provided, only `before` is respected.
    """
    return await _models(
        transport,
        GuildScheduledEventUser,
        "GET",
        f"/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users",
        params=_json(
            limit=limit, with_member=with_member, before=before, after=after
        ),
    )


async def get_guild_template(
    transport: Transport, template_code: str
) -> GuildTemplate:
    """Get a guild template with the given code.

    https://docs.discord.com/developers/resources/guild-template#get-guild-template
    """
    return await _model(
        transport, GuildTemplate, "GET", f"/guilds/templates/{template_code}"
    )


async def get_guild_templates(
    transport: Transport, guild_id: int | Snowflake
) -> list[GuildTemplate]:
    """Get all templates from the guild.

    https://docs.discord.com/developers/resources/guild-template#get-guild-templates
    """
    return await _models(
        transport, GuildTemplate, "GET", f"/guilds/{guild_id}/templates"
    )


async def create_guild_template(
    transport: Transport,
    guild_id: int | Snowflake,
    *,
    name: str,
    description: str | None | MISSING = MISSING,
) -> GuildTemplate:
    """Creates a template for the guild.

    https://docs.discord.com/developers/resources/guild-template#create-guild-template

    Args:
        name:
            Name of the template (1-100 characters).
        description:
            Description for the template (0-120 characters).

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `description` length must be between 0 and 120.
    """
    _check_str_len("name", name, low=1, high=100)
    _check_str_len("description", description, low=0, high=120)

    return await _model(
        transport,
        GuildTemplate,
        "POST",
        f"/guilds/{guild_id}/templates",
        json=_json(name=name, description=description),
    )


async def sync_guild_template(
    transport: Transport,
    guild_id: int | Snowflake,
    template_code: str,
) -> GuildTemplate:
    """Sync the template to the guild's current state.

    https://docs.discord.com/developers/resources/guild-template#sync-guild-template
    """
    return await _model(
        transport,
        GuildTemplate,
        "PUT",
        f"/guilds/{guild_id}/templates/{template_code}",
    )


async def modify_guild_template(
    transport: Transport,
    guild_id: int | Snowflake,
    template_code: str,
    *,
    name: str | MISSING = MISSING,
    description: str | None | MISSING = MISSING,
) -> GuildTemplate:
    """Modify the template's metadata.

    https://docs.discord.com/developers/resources/guild-template#modify-guild-template

    Args:
        name:
            Name of the template (1-100 characters).
        description:
            Description for the template (0-120 characters).

    Raises:
        ValueError:
            - `name` length must be between 1 and 100.
            - `description` length must be between 0 and 120.
    """
    _check_str_len("name", name, low=1, high=100)
    _check_str_len("description", description, low=0, high=120)

    return await _model(
        transport,
        GuildTemplate,
        "PATCH",
        f"/guilds/{guild_id}/templates/{template_code}",
        json=_json(name=name, description=description),
    )


async def delete_guild_template(
    transport: Transport,
    guild_id: int | Snowflake,
    template_code: str,
) -> GuildTemplate:
    """Delete the template.

    https://docs.discord.com/developers/resources/guild-template#delete-guild-template
    """
    return await _model(
        transport,
        GuildTemplate,
        "DELETE",
        f"/guilds/{guild_id}/templates/{template_code}",
    )


async def get_invite(
    transport: Transport,
    invite_code: str,
    *,
    with_counts: bool | MISSING = MISSING,
    guild_scheduled_event_id: int | Snowflake | MISSING = MISSING,
) -> Invite:
    """Get an invite object for the given code.

    https://docs.discord.com/developers/resources/invite#get-invite

    Args:
        with_counts:
            Whether the invite should contain approximate member counts.
        guild_scheduled_event_id:
            The guild scheduled event to include with the invite.
    """
    return await _model(
        transport,
        Invite,
        "GET",
        f"/invites/{invite_code}",
        params=_json(
            with_counts=with_counts,
            guild_scheduled_event_id=guild_scheduled_event_id,
        ),
    )


async def delete_invite(
    transport: Transport, invite_code: str, *, reason: str | None = None
) -> Invite:
    """Delete an invite.

    https://docs.discord.com/developers/resources/invite#delete-invite

    Args:
        reason:
            Audit log reason for this action.
    """
    return await _model(
        transport, Invite, "DELETE", f"/invites/{invite_code}", reason=reason
    )


async def get_target_users(
    transport: Transport, invite_code: str
) -> list[Snowflake]:
    """Get the users allowed to see and accept this invite.

    https://docs.discord.com/developers/resources/invite#get-target-users
    """
    path = f"/invites/{invite_code}/target-users"
    resp = await _request(transport, "GET", path)
    if not isinstance(resp, str):
        raise errors.HTTPError(status=200, method="GET", path=path, body=resp)
    return [
        Snowflake(uid)
        for line in resp.splitlines()[1:]
        if (uid := line.strip())
    ]


async def add_target_user(
    transport: Transport, invite_code: str, user_id: int | Snowflake
) -> None:
    """Add a target user to an existing invite.

    https://docs.discord.com/developers/resources/invite#add-target-user
    """
    await _request(
        transport, "PUT", f"/invites/{invite_code}/target-users/{user_id}"
    )


async def remove_target_user(
    transport: Transport, invite_code: str, user_id: int | Snowflake
) -> None:
    """Remove a target user to an existing invite.

    https://docs.discord.com/developers/resources/invite#remove-target-user
    """
    await _request(
        transport, "DELETE", f"/invites/{invite_code}/target-users/{user_id}"
    )


async def update_target_users(
    transport: Transport,
    invite_code: str,
    *,
    target_users_file: File | MISSING = MISSING,
    target_user_ids: list[int | Snowflake] | MISSING = MISSING,
) -> None:
    """Update the users allowed to see and accept this invite.

    https://docs.discord.com/developers/resources/invite#update-target-users

    Args:
        target_users_file:
            A CSV file with a single column (`user_id`) of user IDs.
        target_user_ids:
            User IDs to serialize into a CSV file and upload.

    Raises:
        ValueError:
            If neither or both of `target_users_file` and `target_user_ids`
            are provided.
    """
    if (target_users_file is MISSING) == (target_user_ids is MISSING):
        raise ValueError(
            "exactly one of 'target_users_file' or 'target_user_ids' "
            "must be provided"
        )
    if target_user_ids is not MISSING:
        csv_data = "\n".join(["user_id", *(str(u) for u in target_user_ids)])
        target_users_file = File(
            csv_data.encode("utf-8"),
            "target_users.csv",
            content_type="text/csv",
        )
    await _request(
        transport,
        "PUT",
        f"/invites/{invite_code}/target-users",
        files={"target_users_file": target_users_file},
    )


async def bulk_add_target_users(
    transport: Transport,
    invite_code: str,
    *,
    user_ids: list[int | Snowflake],
) -> None:
    """Add multiple target users to an existing invite.

    https://docs.discord.com/developers/resources/invite#bulk-add-target-users

    Args:
        user_ids:
            The IDs of users to add (max 1000).

    Raises:
        ValueError:
            If more than 1000 `user_ids` are provided.
    """
    if len(user_ids) > 1000:
        raise ValueError("cannot add more than 1000 'user_ids'")
    await _request(
        transport,
        "POST",
        f"/invites/{invite_code}/target-users/bulk-add",
        json=_json(user_ids=user_ids),
    )


async def bulk_delete_target_users(
    transport: Transport,
    invite_code: str,
    *,
    user_ids: list[int | Snowflake],
) -> None:
    """Remove multiple target users from an existing invite.

    https://docs.discord.com/developers/resources/invite#bulk-delete-target-users

    Args:
        user_ids:
            The IDs of users to remove (max 1000).

    Raises:
        ValueError:
            If more than 1000 `user_ids` are provided.
    """
    if len(user_ids) > 1000:
        raise ValueError("cannot remove more than 1000 'user_ids'")
    await _request(
        transport,
        "POST",
        f"/invites/{invite_code}/target-users/bulk-delete",
        json=_json(user_ids=user_ids),
    )


async def get_target_users_job_status(
    transport: Transport, invite_code: str
) -> GetTargetUsersJobStatusResponse:
    """Get the status of a target users processing job for this invite.

    https://docs.discord.com/developers/resources/invite#get-target-users-job-status
    """
    return await _model(
        transport,
        GetTargetUsersJobStatusResponse,
        "GET",
        f"/invites/{invite_code}/target-users/job-status",
    )


# TODO: Lobby endpoints https://docs.discord.com/developers/resources/lobby
# NOTE: Because this page is dedicated for match making, which is related to
# NOTE: Discord Social SDK stuff, which is low priority for this library


async def get_channel_messages(
    transport: Transport,
    channel_id: int | Snowflake,
    *,
    around: int | Snowflake | MISSING = MISSING,
    before: int | Snowflake | MISSING = MISSING,
    after: int | Snowflake | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> list[Message]:
    """Retrieve the messages in a channel (newest to oldest).

    https://docs.discord.com/developers/resources/message#get-channel-messages

    Args:
        around:
            Get messages around this message ID.
        before:
            Get messages before this message ID.
        after:
            Get messages after this message ID.
        limit:
            Max number of messages to return (1-100). Defaults to 50.

    Raises:
        ValueError:
            - More than one of `around`, `before`, `after` is provided.
            - `limit` is not between 1 and 100.
    """
    if sum(p is not MISSING for p in (around, before, after)) > 1:
        raise ValueError(
            "'around', 'before', and 'after' are mutually exclusive"
        )
    _check_range("limit", limit, low=1, high=100)

    return await _models(
        transport,
        Message,
        "GET",
        f"/channels/{channel_id}/messages",
        params=_json(
            around=around,
            before=before,
            after=after,
            limit=limit,
        ),
    )


async def get_channel_message(
    transport: Transport,
    channel_id: int | Snowflake,
    message_id: int | Snowflake,
) -> Message:
    """Retrieve a specific message in the channel.

    https://docs.discord.com/developers/resources/message#get-channel-message
    """
    return await _model(
        transport,
        Message,
        "GET",
        f"/channels/{channel_id}/messages/{message_id}",
    )
