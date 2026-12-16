"""https://docs.discord.com/developers/resources/lobby"""

from dataclasses import dataclass
from typing import ClassVar

from zcord import bitfields
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.channel import Channel
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class LobbyMember(Model):
    """Represents a member of a lobby.

    [Official docs](https://docs.discord.com/developers/resources/lobby#lobby-member-object-lobby-member-structure)
    """

    id: Snowflake
    """The ID of the user."""

    metadata: dict[str, str] | None | MISSING = MISSING
    """Dictionary of string key/value pairs."""

    flags: bitfields.LobbyMemberFlag | MISSING = MISSING
    """Lobby member flags combined as a bitfield."""

    additional_name: str | MISSING = MISSING
    """An additional 1-80 character display name for the member, \
    such as an in-game character name."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "flags": bitfields.LobbyMemberFlag,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Lobby(Model):
    """Represents a lobby within Discord. Used for match making.

    [Official docs](https://docs.discord.com/developers/resources/lobby#lobby-object-lobby-structure)
    """

    id: Snowflake
    """The ID of this channel."""

    application_id: Snowflake
    """Application that created the lobby."""

    metadata: dict[str, str] | MISSING = MISSING
    """Dictionary of string key/value pairs."""

    members: tuple[LobbyMember, ...]
    """Members of the lobby."""

    linked_channel: Channel | MISSING = MISSING
    """The guild channel linked to the lobby."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "application_id": Snowflake,
        "members": LobbyMember,
        "linked_channel": Channel,
    }
