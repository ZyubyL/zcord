"""https://docs.discord.com/developers/resources/guild"""

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING, ClassVar, Literal

from zcord import _cdn, bitfields, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.channel import Channel, ThreadMember
from zcord.models.emoji import Emoji
from zcord.models.role import Role
from zcord.models.sticker import Sticker
from zcord.models.user import (
    AvatarDecorationData,
    Collectibles,
    Connection,
    User,
)
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class BulkBanResult(Model):
    """Return data for [Bulk Guild Ban endpoint](https://docs.discord.com/developers/resources/guild#bulk-guild-ban)"""

    banned_users: tuple[Snowflake, ...]
    """List of user ids, that were successfully banned."""

    failed_users: tuple[Snowflake, ...]
    """List of user ids, that were not banned."""

    _transforms: ClassVar = {
        "banned_users": Snowflake,
        "failed_users": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class IncidentsData(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#incidents-data-object-incidents-data-structure)
    """

    invites_disabled_until: datetime | None = None
    """When invites get enabled again."""

    dms_disabled_until: datetime | None = None
    """When direct messages get enabled again."""

    dm_spam_detected_at: datetime | None | MISSING = MISSING
    """When the dm spam was detected."""

    raid_detected_at: datetime | None | MISSING = MISSING
    """When the raid was detected."""

    _transforms: ClassVar = {
        "invites_disabled_until": datetime.fromisoformat,
        "dms_disabled_until": datetime.fromisoformat,
        "dm_spam_detected_at": datetime.fromisoformat,
        "raid_detected_at": datetime.fromisoformat,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class PromptOption(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-onboarding-object-prompt-option-structure)
    """

    id: Snowflake
    """ID of the prompt option."""

    channel_ids: tuple[Snowflake, ...]
    """IDs for channels a member is added to when the option is selected."""

    role_ids: tuple[Snowflake, ...]
    """IDs for roles assigned to a member when the option is selected."""

    emoji: Emoji | MISSING = MISSING
    """Emoji of the option."""

    emoji_id: Snowflake | MISSING = MISSING
    """Emoji ID of the option."""

    emoji_name: str | MISSING = MISSING
    """Emoji name of the option."""

    emoji_animated: bool | MISSING = MISSING
    """Whether the emoji is animated."""

    title: str
    """Title of the option."""

    description: str | None = None
    """Description of the option."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "channel_ids": Snowflake,
        "role_ids": Snowflake,
        "emoji": Emoji,
        "emoji_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class OnboardingPrompt(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-onboarding-object-onboarding-prompt-structure)
    """

    id: Snowflake
    """ID of the prompt."""

    type: enums.PromptType
    """Type of prompt."""

    options: tuple[PromptOption, ...]
    """Options available within the prompt."""

    title: str
    """Title of the prompt."""

    single_select: bool
    """Indicates whether users are limited to selecting one option \
    for the prompt."""

    required: bool
    """Indicates whether the prompt is required \
    before a user completes the onboarding flow."""

    in_onboarding: bool
    """Indicates whether the prompt is present in the onboarding flow. \
    If [`False`][], the prompt will only appear in the Channels & Roles tab."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.PromptType,
        "options": PromptOption,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildOnboarding(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-onboarding-object-guild-onboarding-structure)
    """

    guild_id: Snowflake
    """ID of the guild this onboarding is part of."""

    prompts: tuple[OnboardingPrompt, ...]
    """Prompts shown during onboarding and in customize community."""

    default_channel_ids: tuple[Snowflake, ...]
    """Channel IDs that members get opted into automatically."""

    enabled: bool
    """Whether onboarding is enabled in the guild."""

    mode: enums.OnboardingMode
    """Current mode of onboarding."""

    _transforms: ClassVar = {
        "guild_id": Snowflake,
        "prompts": OnboardingPrompt,
        "default_channel_ids": Snowflake,
        "mode": enums.OnboardingMode,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class WelcomeScreenChannel(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#welcome-screen-object-welcome-screen-channel-structure)
    """

    channel_id: Snowflake
    """The channel's ID."""

    description: str
    """The description shown for the channel."""

    emoji_id: Snowflake | None = None
    """The emoji id, if the emoji is custom."""

    emoji_name: str | None = None
    """The emoji name if custom, the unicode character if standard."""

    _transforms: ClassVar = {
        "channel_id": Snowflake,
        "emoji_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class WelcomeScreen(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#welcome-screen-object-welcome-screen-structure)
    """

    description: str | None = None
    """The server description shown in the welcome screen."""

    welcome_channels: tuple[WelcomeScreenChannel, ...]
    """The channels shown in the welcome screen."""

    _transforms: ClassVar = {
        "welcome_channels": WelcomeScreenChannel,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Ban(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#ban-object-ban-structure)
    """

    reason: str | None = None
    """The reason for the ban."""

    user: User
    """The banned user."""

    _transforms: ClassVar = {
        "user": User,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class IntegrationApplication(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#integration-application-object-integration-application-structure)
    """

    id: Snowflake
    """The ID of the app."""

    name: str
    """The name of the app."""

    icon: str | None = None
    """The icon hash of the app."""

    description: str
    """The description of the app."""

    bot: User | MISSING = MISSING
    """The bot associated with this application."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "bot": User,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class IntegrationAccount(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#integration-account-object-integration-account-structure)
    """

    id: str
    """ID of the account."""

    name: str
    """name of the account."""


@dataclass(frozen=True, slots=True, kw_only=True)
class Integration(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#integration-object-integration-structure)
    """

    id: Snowflake
    """Integration ID."""

    name: str
    """Integration name."""

    type: Literal["twitch", "youtube", "discord", "guild_subscription"]
    """Integration type."""

    enabled: bool | MISSING = MISSING
    """Whether this integration is enabled.

    Notes:
        Can be [`MISSING`][] when retrieved through \
        [`AuditLog`][zcord.models.AuditLog].
    """

    syncing: bool | MISSING = MISSING
    """Whether this integration is syncing."""

    role_id: Snowflake | MISSING = MISSING
    """ID that this integration uses for "subscribers"."""

    enable_emoticons: bool | MISSING = MISSING
    """Whether emoticons should be synced for this integration \
    (twitch only currently)."""

    expire_behavior: enums.IntegrationExpireBehavior | MISSING = MISSING
    """The behavior of expiring subscribers."""

    expire_grace_period: int | MISSING = MISSING
    """the grace period (in days) before expiring subscribers."""

    user: User | MISSING = MISSING
    """User for this integration."""

    account: IntegrationAccount
    """Integration account information."""

    synced_at: datetime | MISSING = MISSING
    """When this integration was last synced."""

    subscriber_count: int | MISSING = MISSING
    """How many subscribers this integration has."""

    revoked: bool | MISSING = MISSING
    """Whether this integration has been revoked."""

    application: IntegrationApplication | MISSING = MISSING
    """The bot/OAuth2 application for discord integrations."""

    scopes: tuple[str, ...] | MISSING = MISSING
    """The scopes the application has been authorized for."""

    application_id: Snowflake | MISSING = MISSING
    """The OAuth2 application for Discord integrations.

    Notes:
        Only present when retrieved through [`AuditLog`][zcord.models.AuditLog].
    """

    _transforms: ClassVar = {
        "id": Snowflake,
        "role_id": Snowflake,
        "expire_behavior": enums.IntegrationExpireBehavior,
        "user": User,
        "account": IntegrationAccount,
        "synced_at": datetime.fromisoformat,
        "application": IntegrationApplication,
        "application_id": Snowflake,
    }


# Circular import
Connection._transforms["integrations"] = Integration


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildMember(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-member-object-guild-member-structure)
    """

    user: User | MISSING = MISSING
    """The user this guild member represents."""

    nick: str | None | MISSING = MISSING
    """This user's guild nickname."""

    avatar: str | None | MISSING = MISSING
    """The member's guild avatar hash."""

    banner: str | None | MISSING = MISSING
    """The member's guild banner hash."""

    roles: tuple[Snowflake, ...]
    """Tuple of role IDs."""

    joined_at: datetime | None = None
    """When the user joined the guild."""

    premium_since: datetime | None | MISSING = MISSING
    """When the user started boosting the guild."""

    deaf: bool
    """Whether the user is deafened in voice channels."""

    mute: bool
    """Whether the user is muted in voice channels."""

    flags: bitfields.GuildMemberFlag
    """Guild member flags represented as a bit set."""

    pending: bool | MISSING = MISSING
    """Whether the user has not yet passed the guild's \
    Membership Screening requirements."""

    permissions: bitfields.Permission | MISSING = MISSING
    """Total permissions of the member in the channel, including overwrites."""

    communication_disabled_until: datetime | None | MISSING = MISSING
    """When the user's timeout will expire and the user will be able to \
    communicate in the guild again."""

    avatar_decoration_data: AvatarDecorationData | None | MISSING = MISSING
    """Data for the member's guild avatar decoration."""

    collectibles: Collectibles | None | MISSING = MISSING
    """Data for the member's collectibles."""

    _transforms: ClassVar = {
        "user": User,
        "roles": Snowflake,
        "joined_at": datetime.fromisoformat,
        "premium_since": datetime.fromisoformat,
        "flags": bitfields.GuildMemberFlag,
        "permissions": bitfields.Permission,
        "communication_disabled_until": datetime.fromisoformat,
        "avatar_decoration_data": AvatarDecorationData,
        "collectibles": Collectibles,
    }

    def avatar_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The member's guild avatar URL."""
        raise NotImplementedError(
            "GuildMember.avatar_url needs guild_id and user_id"
        )

    def banner_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The member's guild banner URL."""
        raise NotImplementedError(
            "GuildMember.banner_url needs guild_id and user_id"
        )


# Circular import
ThreadMember._transforms["member"] = GuildMember


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildWidgetSettings(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-widget-settings-object-guild-widget-settings-structure)
    """

    enabled: bool
    """Whether the widget is enabled."""

    channel_id: Snowflake | None = None
    """The widget channel id."""

    _transforms: ClassVar = {
        "channel_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildWidget(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-widget-object-guild-widget-structure)
    """

    id: Snowflake
    """Guild ID."""

    name: str
    """Guild name."""

    instant_invite: str | None = None
    """Instant invite for the guilds specified widget invite channel."""

    channels: tuple[Channel, ...]
    """Voice and stage channels which are accessible by `@everyone`."""

    members: tuple[User, ...]
    """Special widget user objects that includes users presence."""

    presence_count: int
    """Number of online members in this guild."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "channels": Channel,
        "members": User,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildPreview(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/guild#guild-preview-object-guild-preview-structure)
    """

    id: Snowflake
    """guild ID."""

    name: str
    """Guild name."""

    icon: str | None = None
    """Guild's icon hash."""

    splash: str | None = None
    """Guild's splash hash."""

    discovery_splash: str | None = None
    """Guild's discovery splash hash."""

    emojis: tuple[Emoji, ...]
    """Custom guild emojis."""

    features: tuple[str, ...]
    """Enabled guild features."""

    approximate_member_count: int
    """Approximate number of members in this guild."""

    approximate_presence_count: int
    """Approximate number of online members in this guild."""

    description: str | None = None
    """The description for the guild."""

    stickers: tuple[Sticker, ...]
    """Custom guild stickers."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "emojis": Emoji,
        "stickers": Sticker,
    }

    def icon_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild icon URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.icon is None:
            return None
        return _cdn.guild_icon(
            guild_id=self.id, asset_hash=self.icon, ext=ext, size=size
        )

    def splash_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild splash URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.splash is None:
            return None
        return _cdn.guild_splash(
            guild_id=self.id, asset_hash=self.splash, ext=ext, size=size
        )

    def discovery_splash_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild discovery splash URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.discovery_splash is None:
            return None
        return _cdn.guild_discovery_splash(
            guild_id=self.id,
            asset_hash=self.discovery_splash,
            ext=ext,
            size=size,
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class Guild(Model):
    """A Discord Server.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-guild-structure)
    """

    id: Snowflake
    """Guild ID."""

    name: str
    """Guild name."""

    icon: str | None = None
    """The guild's icon hash."""

    icon_hash: str | None | MISSING = MISSING
    """The guild's icon hash, returned when in the template object."""

    splash: str | None | MISSING = MISSING
    """The guild's splash hash."""

    discovery_splash: str | None | MISSING = MISSING
    """The guild's discovery splash hash."""

    owner: bool | MISSING = MISSING
    """[`True`][] if the user is the owner of the guild.

    Notes:
        Only receive via `GET Current User Guilds`
    """

    owner_id: Snowflake
    """User ID of the guild owner."""

    permissions: bitfields.Permission | MISSING = MISSING
    """Total permissions for the user in the guild."""

    region: str | None | MISSING = MISSING
    """Voice region id for the guild (deprecated)."""

    afk_channel_id: Snowflake | None | MISSING = MISSING
    """ID of the guild's afk channel."""

    afk_timeout: Literal[60, 300, 1800, 3600]
    """afk timeout of the guild (in seconds)."""

    widget_enabled: bool | MISSING = MISSING
    """Whether guild widget is enabled."""

    widget_channel_id: Snowflake | None | MISSING = MISSING
    """The channel ID that the widget will generate an invite to."""

    verification_level: enums.VerificationLevel
    """Verification level required for the guild."""

    default_message_notifications: enums.DefaultMessageNotificationLevel
    """default message notifications level for the guild."""

    explicit_content_filter: enums.ExplicitContentFilterLevel
    """Explicit content filter level of the guild."""

    roles: tuple[Role, ...]
    """Roles in the guild."""

    emojis: tuple[Emoji, ...]
    """Custom guild emojis."""

    # WARN: The reason why GuildFeature is not an enum is
    # WARN: because there are so many undocumented features
    # WARN: that adding it will make this become too fragile
    features: tuple[str, ...]
    """Enabled guild features."""

    mfa_level: enums.MFALevel
    """Required MFA level for the guild."""

    application_id: Snowflake | None | MISSING = MISSING
    """Application ID of the guild creator if it is bot-created."""

    system_channel_id: Snowflake | None | MISSING = MISSING
    """The ID of the channel where guild notices such as welcome messages \
    and boost events are posted."""

    system_channel_flags: bitfields.SystemChannelFlag
    """System channel flags."""

    rules_channel_id: Snowflake | None | MISSING = MISSING
    """The ID of the channel where Community guilds \
    can display rules and/or guidelines."""

    max_presences: int | None | MISSING = MISSING
    """The maximum number of presences for the guild."""

    max_members: int | MISSING = MISSING
    """The maximum number of members for the guild."""

    vanity_url_code: str | None | MISSING = MISSING
    """The vanity url code for the guild."""

    description: str | None | MISSING = MISSING
    """The description of the guild."""

    banner: str | None | MISSING = MISSING
    """The guild's banner hash."""

    premium_tier: enums.PremiumTier
    """The guild's premium tier (boost level)."""

    premium_subscription_count: int | MISSING = MISSING
    """The number of boosts this guild currently has."""

    preferred_locale: enums.Locale
    """The preferred locale of a Community guild."""

    public_updates_channel_id: Snowflake | None | MISSING = MISSING
    """The ID of the channel where admins and moderators of Community guilds \
    receive notices from Discord."""

    max_video_channel_users: int | MISSING = MISSING
    """The maximum amount of users in a video channel."""

    max_stage_video_channel_users: int | MISSING = MISSING
    """The maximum amount of users in a stage video channel."""

    approximate_member_count: int | MISSING = MISSING
    """approximate number of members in this guild."""

    approximate_presence_count: int | MISSING = MISSING
    """Approximate number of non-offline members in this guild."""

    welcome_screen: WelcomeScreen | MISSING = MISSING
    """The welcome screen of a Community guild shown to new members."""

    nsfw_level: enums.GuildAgeRestrictionLevel
    """Guild age-restriction level."""

    stickers: tuple[Sticker, ...] | MISSING = MISSING
    """Custom guild stickers."""

    premium_progress_bar_enabled: bool
    """Whether the guild has the boost progress bar enabled."""

    safety_alerts_channel_id: Snowflake | None | MISSING = MISSING
    """The ID of the channel where admins and moderators of Community guilds \
    receive safety alerts from Discord."""

    incidents_data: IncidentsData | MISSING = MISSING
    """The incidents data for this guild."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "owner_id": Snowflake,
        "permissions": bitfields.Permission,
        "afk_channel_id": Snowflake,
        "widget_channel_id": Snowflake,
        "verification_level": enums.VerificationLevel,
        "default_message_notifications": enums.DefaultMessageNotificationLevel,
        "explicit_content_filter": enums.ExplicitContentFilterLevel,
        "roles": Role,
        "emojis": Emoji,
        "mfa_level": enums.MFALevel,
        "application_id": Snowflake,
        "system_channel_id": Snowflake,
        "system_channel_flags": bitfields.SystemChannelFlag,
        "rules_channel_id": Snowflake,
        "premium_tier": enums.PremiumTier,
        "preferred_locale": enums.Locale,
        "public_updates_channel_id": Snowflake,
        "welcome_screen": WelcomeScreen,
        "nsfw_level": enums.GuildAgeRestrictionLevel,
        "stickers": Sticker,
        "safety_alerts_channel_id": Snowflake,
        "incidents_data": IncidentsData,
    }

    def icon_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild icon URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if (icon := self.icon) is None and self.icon_hash is not MISSING:
            icon = self.icon_hash
        if icon is None:
            return None
        return _cdn.guild_icon(
            guild_id=self.id, asset_hash=icon, ext=ext, size=size
        )

    def splash_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild splash URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.splash is None or self.splash is MISSING:
            return None
        return _cdn.guild_splash(
            guild_id=self.id, asset_hash=self.splash, ext=ext, size=size
        )

    def discovery_splash_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild discovery splash URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.discovery_splash is None or self.discovery_splash is MISSING:
            return None
        return _cdn.guild_discovery_splash(
            guild_id=self.id,
            asset_hash=self.discovery_splash,
            ext=ext,
            size=size,
        )

    def banner_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild banner URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.banner is None or self.banner is MISSING:
            return None
        return _cdn.guild_banner(
            guild_id=self.id, asset_hash=self.banner, ext=ext, size=size
        )
