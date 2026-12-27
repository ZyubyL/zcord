"""https://docs.discord.com/developers/resources/application"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar, override

from zcord import _cdn, bitfields, enums
from zcord.missing import MISSING
from zcord.models.base import Model, Payload
from zcord.models.guild import Guild
from zcord.models.team import Team
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class ActivityLocation(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#get-application-activity-instance-activity-location-object)
    """

    id: str
    """Unique identifier for the location."""

    kind: enums.ActivityLocationKind
    """Kind of location."""

    channel_id: Snowflake
    """ID of the Channel."""

    guild_id: Snowflake | None | MISSING = MISSING
    """ID of the Guild."""

    _transforms: ClassVar = {
        "kind": enums.ActivityLocationKind,
        "channel_id": Snowflake,
        "guild_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ActivityInstance(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#get-application-activity-instance-activity-instance-object)
    """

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

    _transforms: ClassVar = {
        "application_id": Snowflake,
        "launch_id": Snowflake,
        "location": ActivityLocation,
        "users": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class InstallParams(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#install-params-object-install-params-structure)
    """

    scopes: tuple[str, ...]
    """Scopes to add the application to the server with."""

    permissions: bitfields.Permission
    """Permissions to request for the bot role."""

    _transforms: ClassVar = {
        "permissions": bitfields.Permission,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ApplicationIntegrationTypeConfiguration(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#application-object-application-integration-type-configuration-object)
    """

    oauth2_install_params: InstallParams | MISSING = MISSING
    """Install params for each installation context's default \
    in-app authorization link."""


@dataclass(frozen=True, slots=True, kw_only=True)
class Application(Model):
    """The "APP" part of the [`Bot`][zcord.Bot].

    [Official docs](https://docs.discord.com/developers/resources/application#application-object)
    """

    id: Snowflake
    """ID of the app."""

    name: str
    """Name of the app"""

    icon: str | None = None
    """Icon hash of the app."""

    description: str
    """Description of the app."""

    rpc_origins: tuple[str, ...] | MISSING = MISSING
    """List of RPC origin URLs, if RPC is enabled."""

    bot_public: bool
    """Whether anyone can add the app to guilds."""

    bot_require_code_grant: bool
    """Whether the app's bot will only join upon completion of the full OAuth2 \
    code grant flow."""

    bot: User | MISSING = MISSING
    """Partial user object for the bot user associated with the app."""

    terms_of_service_url: str | MISSING = MISSING
    """URL of the app's Terms of Service."""

    privacy_policy_url: str | MISSING = MISSING
    """URL of the app's Privacy Policy."""

    owner: User | MISSING = MISSING
    """Partial user object for the owner of the app."""

    verify_key: str
    """Hex encoded key for verification in interactions \
    and the GameSDK's GetTicket"""

    team: Team | None | MISSING = MISSING
    """If the app belongs to a team, \
    this will be a list of the members of that team."""

    guild_id: Snowflake | MISSING = MISSING
    """Guild associated with the app. \
    For example, a developer support server."""

    guild: Guild | MISSING = MISSING
    """Partial object of the associated guild."""

    primary_sku_id: Snowflake | MISSING = MISSING
    """If this app is a game sold on Discord, \
    this field will be the id of the "Game SKU" that is created, if exists."""

    slug: str | MISSING = MISSING
    """If this app is a game sold on Discord, \
    this field will be the URL slug that links to the store page."""

    cover_image: str | MISSING = MISSING
    """App's default rich presence invite cover image hash."""

    flags: bitfields.ApplicationFlag | MISSING = MISSING
    """*(Deprecated)* App's public flags."""

    flags_new: bitfields.ApplicationFlag | MISSING = MISSING
    """App's public flags."""

    approximate_guild_count: int | MISSING = MISSING
    """Approximate count of guilds the app has been added to."""

    approximate_user_install_count: int | MISSING = MISSING
    """Approximate count of users that have installed the app \
    (authorized with `application.commands` as a scope)."""

    approximate_user_authorization_count: int | MISSING = MISSING
    """Approximate count of users that have OAuth2 \
    authorizations for the app."""

    redirect_uris: tuple[str, ...] | MISSING = MISSING
    """Tuple of redirect URIs for the app."""

    interactions_endpoint_url: str | None | MISSING = MISSING
    """Interactions endpoint URL for the app."""

    role_connections_verification_url: str | None | MISSING = MISSING
    """Role connection verification URL for the app."""

    event_webhooks_url: str | None | MISSING = MISSING
    """Event webhooks URL for the app to receive webhook events."""

    event_webhooks_status: enums.ApplicationEventWebhookStatus | MISSING = (
        MISSING
    )
    """If webhook events are enabled for the app."""

    event_webhooks_types: tuple[enums.WebhookEventBodyType, ...] | MISSING = (
        MISSING
    )
    """List of Webhook event types the app subscribes to."""

    tags: tuple[str, ...] | MISSING = MISSING
    """List of tags describing the content and functionality of the app."""

    install_params: InstallParams | MISSING = MISSING
    """Settings for the app's default in-app authorization link."""

    integration_types_config: (
        dict[
            enums.ApplicationIntegrationType,
            ApplicationIntegrationTypeConfiguration,
        ]
        | MISSING
    ) = MISSING
    """Default scopes and permissions \
    for each supported installation context."""

    custom_install_url: str | MISSING = MISSING
    """Default custom authorization URL for the app."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "bot": User,
        "owner": User,
        "team": Team,
        "guild_id": Snowflake,
        "guild": Guild,
        "primary_sku_id": Snowflake,
        "flags": bitfields.ApplicationFlag,
        "flags_new": bitfields.ApplicationFlag,
        "event_webhooks_status": enums.ApplicationEventWebhookStatus,
        "event_webhooks_types": enums.WebhookEventBodyType,
        "install_params": InstallParams,
    }

    @override
    def _check_after(self, payload: Payload) -> Payload:
        if payload.get("flags_new") is not None:
            payload["flags_new"] = str(payload["flags_new"])
        return payload

    def icon_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The application's icon URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.icon is None:
            return None
        return _cdn.application_icon(
            application_id=self.id, asset_hash=self.icon, ext=ext, size=size
        )

    def cover_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The application's cover URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.cover_image is MISSING:
            return None
        return _cdn.application_cover(
            application_id=self.id,
            asset_hash=self.cover_image,
            ext=ext,
            size=size,
        )

    def asset_url(
        self,
        asset_id: str,
        *,
        ext: str | None = None,
        size: VALID_CDN_SIZES = 4096,
    ) -> str:
        """The application's asset URL.

        Args:
            asset_id:
                The asset ID to retrieve the URL.
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        return _cdn.application_asset(
            application_id=self.id, asset_id=asset_id, ext=ext, size=size
        )

    def store_page_asset_url(
        self,
        asset_id: str,
        *,
        ext: str | None = None,
        size: VALID_CDN_SIZES = 4096,
    ) -> str:
        """The application's store page asset URL.

        Args:
            asset_id:
                The asset ID to retrieve the URL.
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        return _cdn.store_page_asset(
            application_id=self.id, asset_id=asset_id, ext=ext, size=size
        )
