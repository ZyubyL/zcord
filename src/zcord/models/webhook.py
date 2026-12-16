"""https://docs.discord.com/developers/resources/webhook"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

from zcord import _cdn, enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.channel import Channel
from zcord.models.guild import Guild
from zcord.models.user import User
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from zcord._cdn import VALID_CDN_SIZES


@dataclass(frozen=True, slots=True, kw_only=True)
class Webhook(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/webhook#webhook-object-webhook-structure)
    """

    id: Snowflake
    """The ID of the webhook."""

    type: enums.WebhookType
    """The type of the webhook."""

    guild_id: Snowflake | None | MISSING = MISSING
    """The guild ID this webhook is for, if any."""

    channel_id: Snowflake | None = None
    """The channel ID this webhook is for, if any."""

    user: User | MISSING = MISSING
    """The user this webhook was created by."""

    name: str | None = None
    """The default name of the webhook."""

    avatar: str | None = None
    """The default user avatar hash of the webhook."""

    token: str | MISSING = MISSING
    """The secure token of the webhook (returned for Incoming Webhooks)."""

    application_id: Snowflake | None = None
    """The bot/OAuth2 application that created this webhook."""

    source_guild: Guild | MISSING = MISSING
    """The guild of the channel that this webhook is following."""

    source_channel: Channel | MISSING = MISSING
    """The channel that this webhook is following."""

    url: str | MISSING = MISSING
    """The URL used for executing the webhook."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.WebhookType,
        "guild_id": Snowflake,
        "channel_id": Snowflake,
        "user": User,
        "application_id": Snowflake,
        "source_guild": Guild,
        "source_channel": Channel,
    }

    def avatar_url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str | None:
        """The default avatar URL for this webhook.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.avatar is None:
            return None
        return _cdn.user_avatar(
            user_id=self.id, asset_hash=self.avatar, ext=ext, size=size
        )
