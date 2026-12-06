"""Collection of Discord enum types."""

from enum import IntEnum


class PremiumType(IntEnum):
    """Nitro subscription level of a user."""

    NONE = 0
    """No Nitro."""

    NITRO_CLASSIC = 1
    """Nitro Classic."""

    NITRO = 2
    """Nitro."""

    NITRO_BASIC = 3
    """Nitro Basic."""
