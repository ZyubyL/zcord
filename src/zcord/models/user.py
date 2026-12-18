"""https://docs.discord.com/developers/resources/user"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

from zcord import _cdn, bitfields, enums
from zcord._color import Color
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from collections.abc import Mapping

    from zcord._cdn import VALID_CDN_SIZES
    from zcord.models.application_role_connection_metadata import (
        ApplicationRoleConnectionMetadata,
    )
    from zcord.models.guild import Integration


@dataclass(frozen=True, slots=True, kw_only=True)
class ApplicationRoleConnection(Model):
    """The role connection object that an application has attached to a user.

    [Official docs](https://docs.discord.com/developers/resources/user#application-role-connection-object-application-role-connection-structure)
    """

    platform_name: str | None | MISSING = MISSING
    """The vanity name of the platform a bot has connected."""

    platform_username: str | None | MISSING = MISSING
    """The username on the platform a bot has connected."""

    metadata: Mapping[ApplicationRoleConnectionMetadata, str] | MISSING = (
        MISSING
    )
    """Object mapping application role connection metadata keys \
    to their `str`-ified value for the user on the platform a bot has connected.
    """


@dataclass(frozen=True, slots=True, kw_only=True)
class Connection(Model):
    """The connection object that the user has attached.

    [Official docs](https://docs.discord.com/developers/resources/user#connection-object-connection-structure)
    """

    id: str
    """ID of the connection account."""

    name: str
    """The username of the connection account."""

    type: enums.Service
    """The service of this connection."""

    revoked: bool | MISSING = MISSING
    """Whether the connection is revoked."""

    integrations: tuple[Integration, ...] | MISSING = MISSING
    """An array of partial server integrations."""

    verified: bool
    """Whether the connection is verified."""

    friend_sync: bool
    """Whether friend sync is enabled for this connection."""

    show_activity: bool
    """Whether activities related to this connection will be shown \
    in presence updates."""

    two_way_link: bool
    """Whether this connection has a corresponding third party OAuth2 token."""

    visibility: enums.VisibilityType
    """Visibility of this connection."""

    _transforms: ClassVar = {
        "type": enums.Service,
        "visibility": enums.VisibilityType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Nameplate(Model):
    """The nameplate the user has.

    [Official docs](https://docs.discord.com/developers/resources/user#nameplate-nameplate-structure)
    """

    sku_id: Snowflake
    """ID of the nameplate SKU."""

    asset: str
    """Path to the nameplate asset."""

    label: str
    """The label of this nameplate. Currently unused."""

    palette: enums.NameplatePalette | str
    """Background color of the nameplate."""

    _transforms: ClassVar = {
        "sku_id": Snowflake,
        "palette": enums.NameplatePalette,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Collectibles(Model):
    """The collectibles the user has, \
    excluding Avatar Decorations and Profile Effects.

    [Official docs](https://docs.discord.com/developers/resources/user#collectibles-collectible-structure)
    """

    nameplate: Nameplate | MISSING = MISSING
    """Nameplate data."""

    _transforms: ClassVar = {
        "nameplate": Nameplate,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class AvatarDecorationData(Model):
    """The data for the user's avatar decoration.

    [Official docs](https://docs.discord.com/developers/resources/user#avatar-decoration-data-object-avatar-decoration-data-structure)
    """

    asset: str
    """Path to the avatar decoration asset."""

    sku_id: Snowflake
    """ID of the decoration's SKU."""

    _transforms: ClassVar = {
        "sku_id": Snowflake,
    }

    def url(self, *, size: VALID_CDN_SIZES = 4096) -> str:
        """This avatar decoration URL.

        Args:
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        return _cdn.avatar_decoration(asset_hash=self.asset, size=size)


@dataclass(frozen=True, slots=True, kw_only=True)
class UserPrimaryGuild(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/user#user-object-user-primary-guild)
    """

    identity_guild_id: Snowflake | None = None
    """The ID of the user's primary guild."""

    identity_enabled: bool | None = None
    """Whether the user is displaying the primary guild's server tag.
    This can be [`None`][] if the system clears the identity, \
    e.g. the server no longer supports tags.
    This will be [`False`][] if the user manually removes their tag."""

    tag: str | None = None
    """The text of the user's server tag."""

    badge: str | None = None
    """The server tag badge hash."""

    _transforms: ClassVar = {
        "identity_guild_id": Snowflake,
    }

    def badge_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The guild tag badge URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.identity_guild_id is None or self.badge is None:
            return None
        return _cdn.guild_tag_badge(
            guild_id=self.identity_guild_id,
            asset_hash=self.badge,
            ext=ext,
            size=size,
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class User(Model):
    """A Discord user.

    [Official docs](https://docs.discord.com/developers/resources/user#user-object-user-structure)
    """

    id: Snowflake
    """The user's ID."""

    username: str
    """The user's username, not unique across the platform."""

    discriminator: str
    """The user's Discord-tag."""

    global_name: str | None | MISSING = MISSING
    """The user's display name, if it is set."""

    avatar: str | None = None
    """The user's avatar hash."""

    bot: bool | MISSING = MISSING
    """Whether the user belongs to an OAuth2 application."""

    system: bool | MISSING = MISSING
    """Whether the user is an Official Discord System user \
    (part of the urgent message system)."""

    mfa_enabled: bool | MISSING = MISSING
    """Whether the user has two factor enabled on their account	identify."""

    banner: str | None | MISSING = MISSING
    """The user's banner hash."""

    accent_color: Color | None | MISSING = MISSING
    """The user's banner color encoded as an integer representation of \
    hexadecimal color code."""

    locale: enums.Locale | MISSING = MISSING
    """The user's chosen language option."""

    verified: bool | MISSING = MISSING
    """Whether the email on this account has been verified."""

    email: str | None | MISSING = MISSING
    """The user's email."""

    flags: bitfields.UserFlag | MISSING = MISSING
    """The flags on a user's account."""

    premium_type: enums.PremiumType
    """The type of Nitro subscription on a user's account."""

    public_flags: bitfields.UserFlag | MISSING = MISSING
    """The public flags on a user's account	identify."""

    avatar_decoration_data: AvatarDecorationData | None | MISSING = MISSING
    """Data for the user's avatar decoration."""

    collectibles: Collectibles | None | MISSING = MISSING
    """"Data for the user's collectibles."""

    primary_guild: UserPrimaryGuild | None | MISSING = MISSING
    """The user's primary guild."""

    # NOTE: Get from GuildWidget
    status: str | MISSING = MISSING
    avatar_url: str | MISSING = MISSING

    _transforms: ClassVar = {
        "id": Snowflake,
        "locale": enums.Locale,
        "flags": bitfields.UserFlag,
        "premium_type": enums.PremiumType,
        "public_flags": bitfields.UserFlag,
        "avatar_decoration_data": AvatarDecorationData,
        "collectibles": Collectibles,
        "primary_guild": UserPrimaryGuild,
        "accent_color": Color,
    }

    def banner_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The user banner URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.banner is None or self.banner is MISSING:
            return None
        return _cdn.user_banner(
            user_id=self.id, asset_hash=self.banner, ext=ext, size=size
        )

    def default_avatar_url(self, *, size: VALID_CDN_SIZES = 4096) -> str:
        """The user default avatar URL (generated by Discord).

        Will always return a .png CDN URL.

        Args:
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        return _cdn.default_user_avatar(
            user_id=self.id, discriminator=self.discriminator, size=size
        )

    # TODO: Temporary until I can resolve avatar_url from GuildWidget
    def avatar_link(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The user avatar URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.

        Notes:
            `ext` and `size` will be ignored \
            if the avatar is gotten from `GuildWidget`
        """
        if self.avatar is None:
            if self.avatar_url is not MISSING:
                return self.avatar_url
            return None
        return _cdn.user_avatar(
            user_id=self.id, asset_hash=self.avatar, ext=ext, size=size
        )

    def primary_guild_badge_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The user's primary guild tag badge URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if (
            self.primary_guild is None
            or self.primary_guild is MISSING
            or self.primary_guild.identity_guild_id is None
            or self.primary_guild.badge is None
        ):
            return None
        return _cdn.guild_tag_badge(
            guild_id=self.primary_guild.identity_guild_id,
            asset_hash=self.primary_guild.badge,
            ext=ext,
            size=size,
        )

    def avatar_decoration_url(
        self, *, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The user avatar decoration URL.

        Args:
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if (
            self.avatar_decoration_data is None
            or self.avatar_decoration_data is MISSING
        ):
            return None
        return self.avatar_decoration_data.url(size=size)
