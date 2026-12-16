"""https://docs.discord.com/developers/resources/guild-template"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar

from zcord.models.base import Model
from zcord.models.guild import Guild
from zcord.models.user import User
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True, kw_only=True)
class GuildTemplate(Model):
    """Represents a code that when used, creates a guild based on a snapshot \
    of an existing guild.

    [Official docs](https://docs.discord.com/developers/resources/guild-template#guild-template-object-guild-template-structure)
    """

    code: str
    """The template code (unique ID)."""

    name: str
    """Template name."""

    description: str | None = None
    """The description for the template."""

    usage_count: int
    """Number of times this template has been used."""

    creator_id: Snowflake
    """The ID of the user who created the template."""

    creator: User
    """The user who created the template."""

    created_at: datetime
    """When this template was created."""

    updated_at: datetime
    """When this template was last synced to the source guild."""

    source_guild_id: Snowflake
    """The ID of the guild this template is based on."""

    serialized_source_guild: Guild
    """The guild snapshot this template contains."""

    is_dirty: bool | None = None
    """Whether the template has unsynced changes."""

    _transforms: ClassVar = {
        "creator_id": Snowflake,
        "creator": User,
        "created_at": datetime.fromisoformat,
        "updated_at": datetime.fromisoformat,
        "source_guild_id": Snowflake,
        "serialized_source_guild": Guild,
    }
