"""https://docs.discord.com/developers/resources/emoji"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

import regex

from zcord import _cdn
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    import re

CUSTOM_EMOJI_REGEX: re.Pattern = regex.compile(
    r"^<(?P<animated>a?):(?P<name>\w{2,32}):(?P<id>\d{17,22})>$"
)
"""Custom emoji regex."""

_EMOJI_REGEX: re.Pattern = regex.compile(r"\X")


def is_unicode_emoji(emoji: str) -> bool:
    """Check if a string is a unicode emoji."""
    clusters = _EMOJI_REGEX.findall(emoji)
    return (
        len(clusters) == 1
        and regex.search(r"\p{Emoji}", clusters[0]) is not None
    )


@dataclass(frozen=True, slots=True, kw_only=True)
class Emoji(Model):
    """[Official docs](https://docs.discord.com/developers/resources/emoji#emoji-object-emoji-structure)"""

    id: Snowflake | None = None
    """The ID of the emoji."""

    # NOTE: In MESSAGE_REACTION_ADD and MESSAGE_REACTION_REMOVE events,
    # NOTE: this can be None
    name: str | None = None
    """The name of the emoji."""

    roles: tuple[Snowflake, ...] | MISSING = MISSING
    """The roles allowed to use the emoji."""

    user: User | MISSING = MISSING
    """The user that uploaded the emoji."""

    require_colons: bool | MISSING = MISSING
    """Whether this emoji must be wrapped in colons."""

    managed: bool | MISSING = MISSING
    """Whether this emoji is managed."""

    animated: bool | MISSING = MISSING
    """Whether this emoji is animated."""

    available: bool | MISSING = MISSING
    """Whether this emoji can be used, may be [`False`][] \
    due to loss of premium subscriptions (boosts)."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "roles": Snowflake,
        "user": User,
    }

    def to_string(self) -> str | None:
        if self.name is not None:
            if is_unicode_emoji(self.name):
                return self.name
            else:
                prefix = "a" if self.animated is not MISSING else ""
                return f"<{prefix}:{self.name}:{self.id}>"

    @classmethod
    def from_string(cls, emoji: str) -> Emoji:
        """Convert a string into an emoji.

        Raises:
            ValueError:
                The emoji is invalid.

        Examples:
            === "Unicode emoji"
                ```py
                Emoji.from_string("\N{BROKEN HEART}")  # With emoji
                Emoji.from_string("\\N{BROKEN HEART}")  # With emoji name
                Emoji.from_string("\\U0001f940")  # With unicode codepoint
                ```
            === "Custom emoji"
                ```py
                Emoji.from_string("<:custom:1234567>") # Static
                Emoji.from_string("<a:custom_animated:1234567>") # Animated
                ```
        """
        if match := CUSTOM_EMOJI_REGEX.fullmatch(emoji):
            return cls(
                name=match["name"],
                id=Snowflake(match["id"]),
                animated=match["animated"] == "a",
            )

        if is_unicode_emoji(emoji):
            return cls(name=emoji)

        raise ValueError(f"Invalid emoji: {emoji!r}")

    def __str__(self) -> str:
        emoji = self.to_string()
        if emoji is not None:
            return emoji
        raise ValueError(f"{self!r} is not a valid emoji")

    def url(
        self, ext: str | None = None, size: _cdn.VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The emoji URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096. Default to 4096.

        Returns:
            - [`None`][] if the emoji doesn't have id (unicode emoji or partial)
            - Emoji CDN URL otherwise.
        """
        if self.id is None:
            return None
        return _cdn.custom_emoji(
            emoji_id=self.id,
            ext=".gif" if self.animated is True else ext,
            size=size,
        )
