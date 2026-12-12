"""https://docs.discord.com/developers/resources/sku"""

from dataclasses import dataclass
from datetime import datetime
from typing import Any, ClassVar

from zcord import bitfields, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class Sku(Model):
    """Represents premium offerings that can be made available \
    to your application's users or guilds.

    [Official docs](https://docs.discord.com/developers/resources/sku#sku-object-sku-structure)
    """

    id: Snowflake
    """ID of SKU."""

    type: enums.SkuType
    """Type of SKU."""

    application_id: Snowflake
    """ID of the parent application."""

    name: str
    """Customer-facing name of your premium offering."""

    slug: str
    """System-generated URL slug based on the SKU's name."""

    flags: bitfields.SkuFlag
    """SKU flags combined as a bitfield."""

    # WARN: Undocumented
    dependent_sku_id: Any | None | MISSING = MISSING
    manifest_labels: Any | None | MISSING = MISSING
    access_type: int | None | MISSING = MISSING
    features: tuple[Any, ...] | None | MISSING = MISSING
    release_date: datetime | None | MISSING = MISSING
    premium: bool | MISSING = MISSING
    show_age_gate: bool | MISSING = MISSING

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.SkuType,
        "application_id": Snowflake,
        "flags": bitfields.SkuFlag,
        # WARN: Undocumented
        "release_date": datetime.fromisoformat,
    }
