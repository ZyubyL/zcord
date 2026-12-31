"""https://docs.discord.com/developers/topics/permissions"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar, Self, override

from zcord import _cdn, bitfields
from zcord._color import Color
from zcord.missing import MISSING
from zcord.models.base import Model, Payload
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class RolePosition(Model):
    """Request data for [modifying guild role positions](https://docs.discord.com/developers/resources/guild#modify-guild-role-positions)"""

    id: Snowflake
    """Role ID."""

    position: int | None | MISSING = MISSING
    """sorting position of the role \
    (roles with the same position are sorted by ID)."""

    _transforms: ClassVar = {
        "id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class RoleColors(Model):
    """
    [Official docs](https://docs.discord.com/developers/topics/permissions#role-object-role-colors-object)
    """

    primary_color: Color
    """The primary color for the role."""

    secondary_color: Color | None = None
    """The secondary color for the role, this will make the role a gradient \
    between the other provided colors."""

    tertiary_color: Color | None = None
    """The tertiary color for the role, this will turn the gradient \
    into a holographic style."""

    _transforms: ClassVar = {
        "primary_color": Color,
        "secondary_color": Color,
        "tertiary_color": Color,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class RoleTags(Model):
    """
    [Official docs](https://docs.discord.com/developers/topics/permissions#role-object-role-tags-structure)
    """

    bot_id: Snowflake | MISSING = MISSING
    """The ID of the bot this role belongs to."""

    integration_id: Snowflake | MISSING = MISSING
    """The ID of the integration this role belongs to."""

    premium_subscriber: bool = False
    """Whether this is the guild's Booster role."""

    subscription_listing_id: Snowflake | MISSING = MISSING
    """The id of this role's subscription sku and listing."""

    available_for_purchase: bool = False
    """This role is available for purchase."""

    guild_connections: bool = False
    """Whether this role is a guild's linked role."""

    _transforms: ClassVar = {
        "bot_id": Snowflake,
        "integration_id": Snowflake,
        "subscription_listing_id": Snowflake,
    }

    _FUNNY_FIELDS = (
        "premium_subscriber",
        "available_for_purchase",
        "guild_connections",
    )

    @classmethod
    def from_payload(
        cls, payload: Payload | MISSING = MISSING
    ) -> Self | MISSING:
        """Discord decided to be funny and say \
        if this field is not `None` this field is `True`."""
        if payload is MISSING:
            return MISSING
        payload = dict(payload)
        for field in cls._FUNNY_FIELDS:
            if payload.get(field, MISSING) is not MISSING:
                payload[field] = True

        return cls._from_payload(payload)

    @override
    def _check_after(self, payload: Payload) -> Payload:
        for field in self._FUNNY_FIELDS:
            if payload.get(field):
                payload[field] = None
            else:
                del payload[field]
        return payload


@dataclass(frozen=True, slots=True, kw_only=True)
class Role(Model):
    """
    [Offiical docs](https://docs.discord.com/developers/topics/permissions#role-object-role-structure)
    """

    id: Snowflake
    """Role ID."""

    name: str
    """Role name."""

    color: Color
    """*(Deprecated)* The role color code."""

    colors: RoleColors
    """The role's colors."""

    hoist: bool
    """If this role is pinned in the user listing."""

    icon: str | None | MISSING = MISSING
    """Role icon hash."""

    unicode_emoji: str | None | MISSING = MISSING
    """Role unicode emoji."""

    position: int
    """Position of this role (roles with the same position are sorted by id)."""

    permissions: bitfields.Permission
    """Permission bit set."""

    managed: bool
    """Whether this role is managed by an integration."""

    mentionable: bool
    """Whether this role is mentionable."""

    tags: RoleTags | MISSING = MISSING
    """The tags this role has."""

    flags: bitfields.RoleFlag
    """Role flags combined as a bitfield."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "colors": RoleColors,
        "permissions": bitfields.Permission,
        "tags": RoleTags.from_payload,
        "flags": bitfields.RoleFlag,
        "color": Color,
    }

    @override
    def _check_after(self, payload: Payload) -> Payload:
        payload["permissions"] = str(payload["permissions"])
        return payload

    def icon_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The role's icon URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.icon is None or self.icon is MISSING:
            return None
        return _cdn.role_icon(
            role_id=self.id, asset_hash=self.icon, ext=ext, size=size
        )
