from __future__ import annotations

import sys
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar

from zcord.api.gateway.bitfields import ActivityFlags, Intents
from zcord.api.model import Model
from zcord.missing import MISSING

if TYPE_CHECKING:
    from zcord.api.gateway.enums import ActivityType, StatusDisplayType
    from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True)
class SessionStartLimit(Model):
    """Session start limits returned by `GET /gateway/bot`."""

    total: int
    """Total number of session starts the current user is allowed."""

    remaining: int
    """Remaining number of session starts."""

    reset_after: int
    """Milliseconds until the limit resets."""

    max_concurrency: int
    """Maximum concurrent identify requests."""


@dataclass(frozen=True, slots=True)
class GetGatewayBotResponse(Model):
    """Response from `GET /gateway/bot`."""

    url: str
    """WebSocket URL to connect to."""

    shards: int
    """Recommended number of shards."""

    session_start_limit: SessionStartLimit
    """Session start limit information."""

    _transforms: ClassVar[dict[str, Any]] = {
        "session_start_limit": SessionStartLimit,
    }


@dataclass(frozen=True, slots=True)
class ActivityButton(Model):
    label: str
    """Text shown on the button (1-32 characters)."""

    url: str
    """URL opened when clicking the button (1-512 characters)."""

    def _check_before(self) -> None:
        if len(self.label) not in range(1, 33):
            raise ValueError("label should be between 1-32 characters.")
        if len(self.url) not in range(1, 513):
            raise ValueError("url should be between 1-512 characters.")


@dataclass(frozen=True, slots=True)
class ActivitySecrets(Model):
    join: str | MISSING = MISSING
    """Secret for joining a party."""

    spectate: str | MISSING = MISSING
    """Secret for spectating a game."""

    match: str | MISSING = MISSING
    """Secret for a specific instanced match."""


@dataclass(frozen=True, slots=True)
class ActivityAssets(Model):
    large_image: str | MISSING = MISSING
    """Large Activity Asset Image."""

    large_text: str | MISSING = MISSING
    """Text displayed when hovering over the large image of the activity."""

    large_url: str | MISSING = MISSING
    """URL that is opened when clicking on the large image."""

    small_image: str | MISSING = MISSING
    """Small Activity Asset Image."""

    small_text: str | MISSING = MISSING
    """Text displayed when hovering over the small image of the activity."""

    small_url: str | MISSING = MISSING
    """URL that is opened when clicking on the small image."""

    invite_cover_image: str | MISSING = MISSING
    """See Activity Asset Image. Displayed as a banner on a Game Invite."""


@dataclass(frozen=True, slots=True)
class ActivityParty(Model):
    id: str | MISSING = MISSING
    """ID of the party."""

    size: tuple[int, ...] | MISSING = MISSING
    """Used to show the party's current and maximum size."""


@dataclass(frozen=True, slots=True)
class ActivityEmoji(Model):
    name: str
    """Name of the emoji."""

    id: Snowflake | MISSING = MISSING
    """ID of the emoji."""

    animated: bool | MISSING = MISSING
    """Whether the emoji is animated."""


@dataclass(frozen=True, slots=True)
class ActivityTimestamp(Model):
    start: int | MISSING = MISSING
    """Unix time (in milliseconds) of when the activity started."""

    end: int | MISSING = MISSING
    """Unix time (in milliseconds) of when the activity ends."""


@dataclass(frozen=True, slots=True)
class Activity(Model):
    name: str
    """Activity's name."""

    type: ActivityType
    """Activity type."""

    created_at: int
    """Unix timestamp (in milliseconds) of when the activity \
    was added to the user's session."""

    url: str | None | MISSING = MISSING
    """Stream URL, is validated when type is \
    [STREAMING][zcord.enums.ActivityType.STREAMING]."""

    timestamps: ActivityTimestamp | MISSING = MISSING
    """Unix timestamps for start and/or end of the game."""

    application_id: Snowflake | MISSING = MISSING
    """Application ID for the game."""

    status_display_type: StatusDisplayType | None | MISSING = MISSING
    """Status display type.
    Controls which field is displayed in the user's status text \
    in the member list."""

    details: str | None | MISSING = MISSING
    """What the player is currently doing."""

    details_url: str | None | MISSING = MISSING
    """URL that is linked when clicking on the details text."""

    state: str | None | MISSING = MISSING
    """User's current party status, or text used for a custom status."""

    state_url: str | None | MISSING = MISSING
    """URL that is linked when clicking on the state text."""

    emoji: ActivityEmoji | None | MISSING = MISSING
    """Emoji used for a custom status."""

    party: ActivityParty | MISSING = MISSING
    """Information for the current party of the player."""

    assets: ActivityAssets | MISSING = MISSING
    """Images for the presence and their hover texts."""

    secrets: ActivitySecrets | MISSING = MISSING
    """Secrets for Rich Presence joining and spectating."""

    instance: bool | MISSING = MISSING
    """Whether or not the activity is an instanced game session."""

    flags: ActivityFlags | MISSING = MISSING
    """Activity flags ORd together, describes what the payload includes."""

    buttons: tuple[ActivityButton, ...] | MISSING = MISSING
    """Custom buttons shown in the Rich Presence (max 2)."""


@dataclass(frozen=True, slots=True)
class GatewayPresenceUpdate(Model):
    activities: list[Activity]
    """User's activities."""

    status: str
    """User's new status."""

    afk: bool
    """Whether or not the client is afk."""

    since: int | None = None
    """Unix time (in milliseconds) of when the client went idle, \
    or [`None`][] if the client is not idle."""


@dataclass(frozen=True, slots=True)
class IdentifyConnectionProperties(Model):
    os: str = sys.platform
    """Operating system."""

    browser: str = "zcord"
    """Library name."""

    device: str = "zcord"
    """Library name."""


@dataclass(frozen=True, slots=True)
class Identify(Model):
    """Gateway IDENTIFY payload data."""

    token: str
    """Authentication token."""

    properties: IdentifyConnectionProperties
    """Connection properties."""

    intents: Intents
    """Gateway Intents you wish to receive."""

    compress: bool | MISSING = MISSING
    """Whether this connection supports compression of packets."""

    large_threshold: int | MISSING = MISSING
    """Value between 50 and 250, total number of members \
    where the gateway will stop sending offline members \
    in the guild member list (Defaults to `50`)."""

    shard: tuple[int, int] | MISSING = MISSING
    """Used for Guild Sharding."""

    presence: GatewayPresenceUpdate | MISSING = MISSING
    """Presence structure for initial presence information."""

    capabilities: int | MISSING = MISSING
    """Bitfield representing capabilities of your gateway client.
    Defaults to `0`."""

    _transforms: ClassVar[dict[str, Any]] = {
        "properties": IdentifyConnectionProperties,
        "intents": Intents,
        "presence": GatewayPresenceUpdate,
    }


@dataclass(frozen=True, slots=True)
class Resume(Model):
    """Gateway RESUME payload data."""

    token: str
    """Session token."""

    session_id: str
    """Session ID."""

    seq: int
    """Last sequence number received."""
