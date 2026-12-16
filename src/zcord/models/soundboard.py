"""https://docs.discord.com/developers/resources/soundboard"""

from dataclasses import dataclass
from typing import ClassVar

from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.user import User
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class SoundboardSound(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/soundboard#soundboard-sound-object-soundboard-sound-structure)
    """

    name: str
    """The name of this sound."""

    sound_id: Snowflake
    """The ID of this sound."""

    volume: float
    """The volume of this sound."""

    emoji_id: Snowflake | None = None
    """The ID of this sound's custom emoji."""

    emoji_name: str | None = None
    """the unicode character of this sound's standard emoji."""

    guild_id: Snowflake | MISSING = MISSING
    """The ID of the guild this sound is in."""

    available: bool
    """Whether this sound can be used, may be [`False`][] \
    due to loss of Server Boosts."""

    user: User | MISSING = MISSING
    """The user who created this sound."""

    _transforms: ClassVar = {
        "sound_id": Snowflake,
        "emoji_id": Snowflake,
        "guild_id": Snowflake,
        "user": User,
    }
