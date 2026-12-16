"""https://docs.discord.com/developers/topics/teams"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

from zcord import _cdn, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class TeamMember(Model):
    """Represent a member in a developer team.

    [Official docs](https://docs.discord.com/developers/topics/teams#data-models-team-member-object)
    """

    membership_state: enums.MembershipState
    """User's membership state on the team."""

    team_id: Snowflake
    """ID of the parent team of which they are a member."""

    user: User
    """User object of the team member."""

    role: str
    """Role of the team member."""

    # WARN: Undocumented
    permissions: tuple[str, ...] | MISSING = MISSING

    _transforms: ClassVar = {
        "membership_state": enums.MembershipState,
        "team_id": Snowflake,
        "user": User,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Team(Model):
    """Represents a bot developer team.

    [Official docs](https://docs.discord.com/developers/topics/teams#data-models-team-object)
    """

    icon: str | None = None
    """Hash of the image of the team's icon."""

    id: Snowflake
    """Unique ID of the team."""

    members: tuple[TeamMember, ...]
    """Members of the team."""

    name: str
    """Name of the team."""

    owner_user_id: Snowflake
    """User ID of the current team owner."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "members": TeamMember,
        "owner_user_id": Snowflake,
    }

    def icon_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The team's icon URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.icon is None:
            return None
        return _cdn.team_icon(
            team_id=self.id, asset_hash=self.icon, ext=ext, size=size
        )
