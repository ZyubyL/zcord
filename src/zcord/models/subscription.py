"""https://docs.discord.com/developers/resources/subscription"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class Subscription(Model):
    """Subscriptions in Discord represent a user making recurring payments \
    for at least one SKU over an ongoing period.

    [Official docs](https://docs.discord.com/developers/resources/subscription#subscription-object)
    """

    id: Snowflake
    """ID of the subscription."""

    user_id: Snowflake
    """ID of the user who is subscribed."""

    sku_ids: tuple[Snowflake, ...]
    """List of SKUs subscribed to."""

    entitlement_ids: tuple[Snowflake, ...]
    """List of entitlements granted for this subscription."""

    renewal_sku_ids: tuple[Snowflake, ...] | None = None
    """List of SKUs that this user will be subscribed to at renewal."""

    current_period_start: datetime
    """Start of the current subscription period."""

    current_period_end: datetime
    """End of the current subscription period."""

    status: enums.SubscriptionStatus
    """Current status of the subscription."""

    canceled_at: datetime | None = None
    """When the subscription was canceled."""

    country: str | MISSING = MISSING
    """Country code of the payment source used to purchase the subscription. \
    Missing unless queried with a private OAuth scope."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "juser_id": Snowflake,
        "sku_ids": Snowflake,
        "entitlement_ids": Snowflake,
        "renewal_sku_ids": Snowflake,
        "current_period_start": datetime.fromisoformat,
        "current_period_end": datetime.fromisoformat,
        "status": enums.SubscriptionStatus,
        "canceled_at": datetime.fromisoformat,
    }
