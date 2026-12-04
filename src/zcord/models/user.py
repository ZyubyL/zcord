from dataclasses import dataclass
from typing import ClassVar

from zcord.enums.user import PremiumType
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True)
class AvatarDecorationData(Model):
    """The avatar decoration a user has equipped."""

    asset: str
    """Path to the avatar decoration asset."""

    sku_id: Snowflake
    """ID of the decoration's SKU."""

    _transforms: ClassVar = {
        "sku_id": Snowflake,
    }

@dataclass(frozen=True, slots=True)
class User(Model):
    """A Discord user."""

    id: Snowflake
    """The user's ID."""

    username: str
    """The user's username."""

    discriminator: str
    """The user's Discord tag."""

    global_name: str | None | MISSING = MISSING
    """The user's display name."""

    avatar: str | None | MISSING = MISSING
    """The user's avatar hash."""

    bot: bool | MISSING = MISSING
    """Whether the user belongs to an OAuth2 application."""

    system: bool | MISSING = MISSING
    """Whether the user is an Official Discord system user."""

    mfa_enabled: bool | MISSING = MISSING
    """Whether the user has two factor authentication enabled."""

    banner: str | None | MISSING = MISSING
    """The user's banner hash."""

    accent_color: int | None | MISSING = MISSING
    """The user's banner color as an integer."""

    locale: str | MISSING = MISSING
    """The user's chosen language option."""

    verified: bool | MISSING = MISSING
    """Whether the email on this account has been verified."""

    email: str | None | MISSING = MISSING
    """The user's email."""

    flags: int | MISSING = MISSING
    """The flags on the user's account."""

    premium_type: PremiumType | MISSING = MISSING
    """The type of Nitro subscription on the user's account."""

    public_flags: int | MISSING = MISSING
    """The public flags on the user's account."""

    avatar_decoration_data: AvatarDecorationData | MISSING = MISSING
    """The user's avatar decoration."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "premium_type": PremiumType,
        "avatar_decoration_data": AvatarDecorationData,
    }
