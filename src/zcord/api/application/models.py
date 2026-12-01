from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar

from zcord import cdn
from zcord.api.application.bitfields import ApplicationFlags
from zcord.api.application.enums import (
    ActivityLocationKind,
    ApplicationIntegrationType,
    EventWebhookStatus,
)
from zcord.api.guild.models import Guild
from zcord.api.model import Model
from zcord.api.permissons.bitfields import Permission
from zcord.api.team.models import Team
from zcord.api.user.models import User
from zcord.api.webhook_events.enums import WebhookEventType
from zcord.missing import MISSING
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord import types
    from zcord.utils.image_data import ImageData


@dataclass(frozen=True, slots=True)
class ActivityLocation(Model):
    id: str
    """Unique identifier for the location."""

    kind: ActivityLocationKind
    """Enum describing kind of location."""

    channel_id: Snowflake
    """ID of the Channel."""

    guild_id: Snowflake | None | MISSING = MISSING
    """ID of the Guild."""

    _transforms: ClassVar[dict[str, Any]] = {
        "kind": ActivityLocationKind,
        "channel_id": Snowflake,
        "guild_id": Snowflake,
    }


@dataclass(frozen=True, slots=True)
class ActivityInstance(Model):
    application_id: Snowflake
    """Application ID."""

    instance_id: str
    """Activity Instance ID."""

    launch_id: Snowflake
    """Unique identifier for the launch."""

    location: ActivityLocation
    """Location the instance is running in."""

    users: tuple[Snowflake, ...]
    """IDs of the Users currently connected to the instance."""

    _transforms: ClassVar[dict[str, Any]] = {
        "application_id": Snowflake,
        "launch_id": Snowflake,
        "location": ActivityLocation,
        "users": Snowflake,
    }


@dataclass(frozen=True, slots=True)
class EditCurrentApplication(Model):
    """Used in updating current application REST endpoint."""

    custom_install_url: str | MISSING = MISSING
    """Default custom authorization URL for the app, if enabled."""

    description: str | MISSING = MISSING
    """Description of the app."""

    role_connections_verification_url: str | MISSING = MISSING
    """Role connection verification URL for the app."""

    install_params: InstallParams | MISSING = MISSING
    """Settings for the app's default in-app authorization link, if enabled."""

    integration_types_config: (
        dict[
            ApplicationIntegrationType,
            ApplicationIntegrationTypeConfiguration,
        ]
        | MISSING
    ) = MISSING
    """Default scopes and permissions for each supported \
    installation context."""

    flags: ApplicationFlags | MISSING = MISSING
    """App's public flags."""

    icon: ImageData | None | MISSING = MISSING
    """Icon for the app."""

    cover_image: ImageData | None | MISSING = MISSING
    """Default rich presence invite cover image for the app."""

    interactions_endpoint_url: str | MISSING = MISSING
    """Interactions endpoint URL for the app."""

    tags: list[str] | MISSING = MISSING
    """List of tags describing the content and functionality of the app \
    (max of 20 characters per tag). Max of 5 tags."""

    event_webhooks_url: str | MISSING = MISSING
    """Event webhooks URL for the app to receive webhook events."""

    event_webhooks_status: EventWebhookStatus | MISSING = MISSING
    """If webhook events are enabled for the app."""

    event_webhooks_types: list[str] | MISSING = MISSING
    """List of Webhook event types to subscribe to."""


@dataclass(frozen=True, slots=True)
class InstallParams(Model):
    """Settings for the app's default in-app authorization link."""

    scopes: tuple[str, ...]
    """The scopes to request during installation."""

    permissions: Permission
    """The permissions to request for the bot role."""

    _transforms: ClassVar[dict[str, Any]] = {
        "permissions": Permission,
    }


@dataclass(frozen=True, slots=True)
class ApplicationIntegrationTypeConfiguration(Model):
    oauth2_install_params: InstallParams | MISSING = MISSING
    """Install params for each installation context's \
    default in-app authorization link."""

    _transforms: ClassVar[dict[str, Any]] = {
        "oauth2_install_params": InstallParams,
    }


@dataclass(frozen=True, slots=True)
class Application(Model):
    """Represent a Discord application."""

    id: Snowflake
    """The ID of the app."""

    name: str
    """The name of the app."""

    icon: str | None
    """Icon hash of the app."""

    description: str
    """The description of the app."""

    bot_public: bool
    """Whether the bot is a public bot."""

    bot_require_code_grant: bool
    """Whether a full OAuth2 code grant flow is needed to add the bot."""

    verify_key: str
    """Hex encoded key for verification in interaction."""

    team: Team | None
    """A list of member from the app's team, if the app belongs to one."""

    rpc_origins: tuple[str, ...] | MISSING = MISSING
    """A list of RPC origin URLs, if RPC is enabled."""

    bot: User | MISSING = MISSING
    """The bot user of the app."""

    terms_of_service_url: str | MISSING = MISSING
    """The app's ToS URL."""

    privacy_policy_url: str | MISSING = MISSING
    """The app's Privacy Policy URL."""

    owner: User | MISSING = MISSING
    """The owner of the bot."""

    guild_id: Snowflake | MISSING = MISSING
    """The guild ID associated with the app."""

    guild: Guild | MISSING = MISSING
    """The guild associated with the app."""

    primary_sku_id: Snowflake | MISSING = MISSING
    """If the app is a game sold on Discord, \
    this field is the ID of the Game SKU that is created.
    """

    slug: str | MISSING = MISSING
    """If the app is a game sold on Discord, \
    this field is the URL slug that links to the store page.
    """

    cover_image: str | MISSING = MISSING
    """The cover image hash for the app's default rich presence invite."""

    flags: ApplicationFlags | MISSING = MISSING
    """The app's public flags."""

    approximate_guild_count: int | MISSING = MISSING
    """The appoximated number of guilds the app has been added to."""

    approximate_user_install_count: int | MISSING = MISSING
    """The approximated number of users that have installed the app."""

    approximate_user_authorization_count: int | MISSING = MISSING
    """The approximated number of users that have OAuth2 authorization \
    for the app.
    """

    redirect_uris: tuple[str, ...] | MISSING = MISSING
    """A list of redirect URIs for the app."""

    interactions_endpoint_url: str | None | MISSING = MISSING
    """The interactions endpoint URL for the app."""

    role_connections_verification_url: str | None | MISSING = MISSING
    """Role connection verification URL for the app."""

    event_webhooks_url: str | None | MISSING = MISSING
    """Webhook URL for the app to receive webhook events."""

    event_webhooks_status: EventWebhookStatus | MISSING = MISSING
    """Status of the app's webhook events."""

    event_webhooks_types: tuple[WebhookEventType, ...] | MISSING = MISSING
    """A list of webhook event types the app subscribes to."""

    tags: tuple[str, ...] | MISSING = MISSING
    """A list of tags describing the content and functionality of the app."""

    install_params: InstallParams | MISSING = MISSING
    """Settings for the app's default in-app authorization link."""

    integration_types_config: dict | MISSING = MISSING
    """
    Default scopes and permissions for each supported installation context.
    """

    custom_install_url: str | MISSING = MISSING
    """Default custom authorization URL for the app."""

    _transforms: ClassVar[dict] = {
        "id": Snowflake,
        "bot": User,
        "flags": ApplicationFlags,
        "owner": User,
        "guild_id": Snowflake,
        "guild": Guild,
        "primary_sku_id": Snowflake,
        "team": Team,
        "install_params": InstallParams,
        "event_webhooks_status": EventWebhookStatus,
        "webhook_event_types": WebhookEventType,
    }

    def icon_url(
        self,
        *,
        size: int = cdn.MAX_SIZE,
        format: types.ImageFormat | None = None,
    ) -> str | None:
        """The application icon URL if available."""
        if not self.icon:
            return None
        return cdn.application_icon_cover(
            app_id=self.id,
            hash=self.icon,
            size=size,
            format=format,
        )

    def cover_url(
        self,
        *,
        size: int = cdn.MAX_SIZE,
        format: types.ImageFormat | None = None,
    ) -> str | None:
        """The application default rich presence invite cover image."""
        if self.cover_image is MISSING:
            return None
        return cdn.application_icon_cover(
            app_id=self.id,
            hash=self.cover_image,
            size=size,
            format=format,
        )


@dataclass(frozen=True, slots=True)
class _ApplicationUpdate(Model):
    """Private used class for Application.update."""

    # https://docs.discord.com/developers/resources/application#edit-current-application
    # The main design here is for the rest of the flow not worrying
    # about a billion params from the update method

    custom_install_url: str | MISSING = MISSING
    description: str | MISSING = MISSING
    role_connections_verification_url: str | MISSING = MISSING
    install_params: InstallParams | MISSING = MISSING
    integration_types_config: dict | MISSING = MISSING
    flags: ApplicationFlags | MISSING = MISSING
    icon: Any | MISSING = MISSING
    cover_image: Any | MISSING = MISSING
    interactions_endpoint_url: str | MISSING = MISSING
    tags: tuple[str, ...] | MISSING = MISSING
    event_webhooks_url: str | MISSING = MISSING
    event_webhooks_status: EventWebhookStatus | MISSING = MISSING
    event_webhooks_types: tuple[WebhookEventType, ...] | MISSING = MISSING
