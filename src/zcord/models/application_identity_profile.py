"""https://docs.discord.com/developers/resources/application-identity-profile"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar

from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord import enums


def _dynamic_field_value(data: Any):
    if isinstance(data, dict):
        return Media._from_payload(data)
    try:
        return float(data)
    except ValueError:
        return str(data)


@dataclass(frozen=True, slots=True, kw_only=True)
class Media(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#media-object)
    """

    url: str
    """URL of the media asset."""


@dataclass(frozen=True, slots=True, kw_only=True)
class DynamicField(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#dynamic-field-object)
    """

    type: enums.DynamicFieldType
    """Type of the dynamic field."""

    name: str
    """The field name."""

    value: str | float | Media
    """The value of this dynamic field."""

    _transforms: ClassVar = {
        "value": _dynamic_field_value,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class PrimaryProfileData(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#primary-profile-data-object)
    """

    season: str | MISSING = MISSING
    """Current season name (e.g. "Season 3")."""

    rank_name: str | MISSING = MISSING
    """Current rank name (e.g. "Silver")."""

    rank_image: Media | MISSING = MISSING
    """Image representing the current rank."""

    highest_rank: str | MISSING = MISSING
    """Highest rank achieved."""

    highest_rank_image: Media | MISSING = MISSING
    """Image representing the highest rank achieved."""

    featured_played_character: str | MISSING = MISSING
    """Name of the featured played character."""

    featured_played_character_image: Media | MISSING = MISSING
    """Image of the featured played character."""

    playtime_hours: float | MISSING = MISSING
    """Total playtime in hours; accepts decimal values (e.g. `69.41`)."""

    total_wins: int | MISSING = MISSING
    """Total number of wins."""

    current_period_wins: int | MISSING = MISSING
    """Wins in the current period (e.g. season)."""

    total_games: int | MISSING = MISSING
    """Total number of games played."""

    current_period_games: int | MISSING = MISSING
    """Games played in the current period."""

    total_kills: int | MISSING = MISSING
    """Total number of kills."""

    current_period_kills: int | MISSING = MISSING
    """Kills in the current period."""

    total_assists: int | MISSING = MISSING
    """Total number of assists."""

    current_period_assists: int | MISSING = MISSING
    """Assists in the current period."""

    total_deaths: int | MISSING = MISSING
    """Total number of deaths."""

    current_period_deaths: int | MISSING = MISSING
    """Deaths in the current period."""

    _transforms: ClassVar = {
        "rank_image": Media,
        "highest_rank_image": Media,
        "featured_played_character_image": Media,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ProfileData(Model):
    primary: PrimaryProfileData | MISSING = MISSING
    """Pre-configured game stat fields."""

    dynamic: tuple[DynamicField] | MISSING = MISSING
    """Custom game stat fields."""

    _transforms: ClassVar = {
        "primary": PrimaryProfileData,
        "dynamic": DynamicField,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ApplicationIdentityProfile(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#application-identity-profile-object)
    """

    username: str | None = None
    """The user's username in the external system."""

    metadata: Any
    """arbitrary game-defined data.
    Not consumed by Discord, stored for the application's own use."""

    data: ProfileData | None = None
    """The profile data containing game stats."""

    _transforms: ClassVar = {
        "data": ProfileData,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ApplicationIdentity(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#application-identity-object-application-identity-structure)
    """

    user_id: Snowflake
    """The Discord user's ID."""

    provider_type: str
    """The external account provider type."""

    provider_id: str | MISSING = MISSING
    """Provider-specific identifier used to disambiguate identities."""

    provider_issued_user_id: str
    """The user's ID in the external system."""

    _transforms: ClassVar = {
        "user_id": Snowflake,
    }
