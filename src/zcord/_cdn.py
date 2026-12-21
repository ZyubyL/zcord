"""https://docs.discord.com/developers/reference#image-formatting"""

from typing import Final, Literal, SupportsInt

BASE_CDN_URL: Final = "https://cdn.discordapp.com/"

VALID_CDN_FORMATS: Final = Literal[
    ".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif", ".json"
]
"""Valid media extensions for CDN links."""

type VALID_CDN_SIZES = Literal[16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
"""Valid media size values for CDN links."""

_CDN_SIZE_VALUES: Final = (16, 32, 64, 128, 256, 512, 1024, 2048, 4096)

_IMG: Final = (".jpg", ".jpeg", ".png", ".webp", ".avif")
_IMG_ANIM: Final = (*_IMG, ".gif")
_STICKER: Final = (".png", ".json", ".gif")


def _pick_best_format(asset_hash: str) -> str:
    if asset_hash.startswith("a_"):
        return ".gif"
    return ".png"


def _build(
    path: str,
    asset_hash: str,
    *,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
    base: str = BASE_CDN_URL,
    allowed: tuple[str, ...] = _IMG_ANIM,
) -> str:
    url = base + path + asset_hash
    if ext is None:
        ext = _pick_best_format(asset_hash)
        if ext not in allowed:
            ext = ".png"
    else:
        ext = ("" if ext.startswith(".") else ".") + ext.lower()
        if ext not in allowed:
            raise ValueError(
                f"ext must be one of {', '.join(allowed)}. found '{ext}'"
            )
    if size not in _CDN_SIZE_VALUES:
        raise ValueError(
            "size must be one of "
            f"{', '.join([str(s) for s in _CDN_SIZE_VALUES])}. "
            f"found '{size}'"
        )
    return (
        url
        + ext
        + "?size="
        + str(size)
        + ("&animated=true" if ext in (".avif", ".webp") else "")
    )


def custom_emoji(
    *,
    emoji_id: SupportsInt,
    animated: bool = False,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    if ext is None:
        ext = ".gif" if animated else ".png"
    return _build("emojis/", str(emoji_id), ext=ext, size=size)


def guild_icon(
    *,
    guild_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"icons/{guild_id}/", asset_hash, ext=ext, size=size)


def guild_splash(
    *,
    guild_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"splashes/{guild_id}/", asset_hash, ext=ext, size=size, allowed=_IMG
    )


def guild_discovery_splash(
    *,
    guild_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"discovery-splashes/{guild_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def guild_banner(
    *,
    guild_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"banners/{guild_id}/", asset_hash, ext=ext, size=size)


def user_banner(
    *,
    user_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"banners/{user_id}/", asset_hash, ext=ext, size=size)


def default_user_avatar(
    *,
    user_id: SupportsInt,
    discriminator: str = "0",
    size: VALID_CDN_SIZES = 4096,
) -> str:
    if discriminator == "0":
        index = (int(user_id) >> 22) % 6
    else:
        index = int(discriminator) % 5
    return _build("embed/avatars/", str(index), ext=".png", size=size)


def user_avatar(
    *,
    user_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"avatars/{user_id}/", asset_hash, ext=ext, size=size)


def guild_member_avatar(
    *,
    guild_id: SupportsInt,
    user_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guilds/{guild_id}/users/{user_id}/avatars/",
        asset_hash,
        ext=ext,
        size=size,
    )


def avatar_decoration(
    *,
    asset_hash: str,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        "avatar-decoration-presets/",
        asset_hash,
        ext=".png",
        size=size,
        allowed=(".png",),
    )


def application_icon(
    *,
    application_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-icons/{application_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def application_cover(
    *,
    application_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-icons/{application_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def application_asset(
    *,
    application_id: SupportsInt,
    asset_id: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/",
        asset_id,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def achievement_icon(
    *,
    application_id: SupportsInt,
    achievement_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/achievements/{achievement_id}/icons/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def store_page_asset(
    *,
    application_id: SupportsInt,
    asset_id: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/store/",
        asset_id,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def sticker_pack_asset(
    *,
    id: SupportsInt,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        "app-assets/710982414301790216/store/",
        str(id),
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def team_icon(
    *,
    team_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"team-icons/{team_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def sticker(
    *,
    sticker_id: SupportsInt,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    ext_norm = ("." + ext.lstrip(".").lower()) if ext is not None else None
    base = BASE_CDN_URL
    if ext_norm == ".gif":
        base = "https://media.discordapp.net/"
    return _build(
        "stickers/",
        str(sticker_id),
        ext=ext,
        size=size,
        base=base,
        allowed=_STICKER,
    )


def role_icon(
    *,
    role_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"role-icons/{role_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def guild_scheduled_event_cover(
    *,
    scheduled_event_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guild-events/{scheduled_event_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )


def guild_member_banner(
    *,
    guild_id: SupportsInt,
    user_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guilds/{guild_id}/users/{user_id}/banners/",
        asset_hash,
        ext=ext,
        size=size,
    )


def guild_tag_badge(
    *,
    guild_id: SupportsInt,
    asset_hash: str,
    ext: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guild-tag-badges/{guild_id}/",
        asset_hash,
        ext=ext,
        size=size,
        allowed=_IMG,
    )
