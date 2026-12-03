from datetime import UTC, datetime
from typing import Final

DISCORD_EPOCH: Final = 1420070400000
"""Unix time (in milliseconds) of the first Discord snowflake."""


class Snowflake(int):
    """Discord unique identifier."""

    __slots__ = ()

    @property
    def created_at(self) -> datetime:
        """When the snowflake was created."""
        ms = (int(self) >> 22) + DISCORD_EPOCH
        return datetime.fromtimestamp(ms / 1000, tz=UTC)
