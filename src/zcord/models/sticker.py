"""https://docs.discord.com/developers/resources/sticker"""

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
class StickerItem(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/sticker#sticker-item-object-sticker-item-structure)
    """

    id: Snowflake
    """ID of the sticker."""

    name: str
    """Name of the sticker."""

    format_type: enums.StickerFormatType
    """Type of sticker format."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "format_type": enums.StickerFormatType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Sticker(Model):
    """Represents a sticker that can be sent in messages.

    [Official docs](https://docs.discord.com/developers/resources/sticker#sticker-object-sticker-structure)
    """

    id: Snowflake
    """ID of the sticker."""

    pack_id: Snowflake | MISSING = MISSING
    """For standard stickers, id of the pack the sticker is from."""

    name: str
    """Name of the sticker."""

    description: str | None = None
    """Description of the sticker."""

    tags: str
    """Autocomplete/suggestion tags for the sticker."""

    type: enums.StickerType
    """Type of sticker."""

    format_type: enums.StickerFormatType
    """Type of sticker format."""

    available: bool | MISSING = MISSING
    """Whether this guild sticker can be used, may be [`False`][] \
    due to loss of Server Boosts."""

    guild_id: Snowflake | MISSING = MISSING
    """ID of the guild that owns this sticker."""

    user: User | MISSING = MISSING
    """The user that uploaded the guild sticker."""

    sort_value: int | MISSING = MISSING
    """the standard sticker's sort order within its pack."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "pack_id": Snowflake,
        "type": enums.StickerType,
        "format_type": enums.StickerFormatType,
        "guild_id": Snowflake,
        "user": User,
    }

    def url(
        self, *, ext: str | None = None, size: VALID_CDN_SIZES = 4096
    ) -> str:
        """The sticker's URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if ext is None:
            ext = {
                enums.StickerFormatType.GIF: ".gif",
                enums.StickerFormatType.APNG: ".png",
                enums.StickerFormatType.LOTTIE: ".json",
                enums.StickerFormatType.PNG: ".png",
            }.get(self.format_type, ".png")
        return _cdn.sticker(sticker_id=self.id, ext=ext, size=size)


@dataclass(frozen=True, slots=True, kw_only=True)
class StickerPack(Model):
    """Represents a pack of standard stickers.

    [Official docs](https://docs.discord.com/developers/resources/sticker#sticker-pack-object-sticker-pack-structure)
    """

    id: Snowflake
    """ID of the sticker pack."""

    stickers: tuple[Sticker, ...]
    """The stickers in the pack."""

    name: str
    """Name of the sticker pack."""

    sku_id: Snowflake
    """ID of the pack's SKU."""

    cover_sticker_id: Snowflake | MISSING = MISSING
    """ID of a sticker in the pack which is shown as the pack's icon."""

    description: str
    """Description of the sticker pack."""

    banner_asset_id: Snowflake | MISSING = MISSING
    """ID of the sticker pack's banner image."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "stickers": Sticker,
        "sku_id": Snowflake,
        "cover_sticker_id": Snowflake,
        "banner_asset_id": Snowflake,
    }

    def url(
        self,
        *,
        ext: str | None = None,
        size: VALID_CDN_SIZES = 4096,
    ) -> str | None:
        """The sticker pack banner URL.

        Args:
            ext:
                The file extension for this URL, or auto when omitted.
            size:
                The image size for this URL, must be a power of 2 between \
                16 and 4096.
        """
        if self.banner_asset_id is MISSING:
            return None
        return _cdn.sticker_pack_asset(
            id=self.banner_asset_id, ext=ext, size=size
        )
