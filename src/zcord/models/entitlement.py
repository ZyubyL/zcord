"""https://docs.discord.com/developers/resources/entitlement"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class Entitlement(Model):
    """Represent that a user or guild has access to a premium offering.

    [Official docs](https://docs.discord.com/developers/resources/entitlement#entitlement-object-entitlement-structure)
    """

    id: Snowflake
    """ID of the entitlement."""

    sku_id: Snowflake
    """ID of the SKU."""

    application_id: Snowflake
    """ID of the parent application."""

    user_id: Snowflake | MISSING = MISSING
    """ID of the user that is granted access to the entitlement's SKU."""

    type: enums.EntitlementType
    """Type of entitlement."""

    deleted: bool
    """Whether the entitlement was deleted."""

    starts_at: datetime | None = None
    """When the entitlement validity period starts."""

    ends_at: datetime | None = None
    """When the entitlement validity period ends."""

    guild_id: Snowflake | MISSING = MISSING
    """ID of the guild that is granted access to the entitlement's SKU."""

    consumed: bool | MISSING = MISSING
    """For consumable items, whether or not the entitlement \
    has been consumed."""

    # WARN: They did not document these, but they are in the example object.
    promotion_id: Snowflake | MISSING = MISSING
    gift_code_flags: int
    subscription_id: Snowflake | MISSING = MISSING

    _transforms: ClassVar = {
        "id": Snowflake,
        "sku_id": Snowflake,
        "application_id": Snowflake,
        "user_id": Snowflake,
        "type": enums.EntitlementType,
        "starts_at": datetime.fromisoformat,
        "ends_at": datetime.fromisoformat,
        "guild_id": Snowflake,
        # WARN: Undocumented
        "promotion_id": Snowflake,
        "subscription_id": Snowflake,
    }
