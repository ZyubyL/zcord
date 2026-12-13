"""https://docs.discord.com/developers/reference#image-formatting"""

from typing import Final, Literal, SupportsInt

BASE_CDN_URL: Final = "https://cdn.discordapp.com/"
VALID_CDN_SIZES: Final = Literal[16, 32, 64, 128, 256, 512, 1024, 2048, 4096]


def _pick_best_format(hash: str) -> str:
    if hash.startswith("a_"):
        return ".gif"
    return ".png"


def _build(
    path: str,
    hash: str,
    *,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    url = BASE_CDN_URL + path + hash
    if format is None:
        format = _pick_best_format(hash)
    return (
        url
        + format
        + "?size="
        + str(size)
        + ("&animated=true" if format in (".avif", ".webp") else "")
    )


def custom_emoji(
    *,
    emoji_id: SupportsInt,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build("emojis/", str(emoji_id), format=format, size=size)


def guild_icon(
    *,
    guild_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"icons/{guild_id}/", hash, format=format, size=size)


def guild_splash(
    *,
    guild_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"splashes/{guild_id}/", hash, format=format, size=size)


def guild_discovery_splash(
    *,
    guild_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"discovery-splashes/{guild_id}/", hash, format=format, size=size
    )


def guild_banner(
    *,
    guild_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"banners/{guild_id}/", hash, format=format, size=size)


def user_banner(
    *,
    user_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"banners/{user_id}/", hash, format=format, size=size)


def default_user_avatar(
    *,
    user_id: SupportsInt,
    discriminator: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    if discriminator is None:
        index = (int(user_id) >> 22) % 6
    else:
        index = int(discriminator) % 5
    return _build("embed/avatars/", str(index), format=".png", size=size)


def user_avatar(
    *,
    user_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"avatars/{user_id}/", hash, format=format, size=size)


def guild_member_avatar(
    *,
    guild_id: SupportsInt,
    user_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guilds/{guild_id}/users/{user_id}/avatars/",
        hash,
        format=format,
        size=size,
    )


def avatar_decoration(
    *,
    hash: str,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build("avatar-decoration-presets/", hash, format=".png", size=size)


def application_icon(
    *,
    application_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-icons/{application_id}/", hash, format=format, size=size
    )


def application_cover(
    *,
    application_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-icons/{application_id}/", hash, format=format, size=size
    )


def application_asset(
    *,
    application_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/", hash, format=format, size=size
    )


def achievement_icon(
    *,
    application_id: SupportsInt,
    achievement_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/achievements/{achievement_id}/",
        hash,
        format=format,
        size=size,
    )


def store_page_asset(
    *,
    application_id: SupportsInt,
    asset_id: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"app-assets/{application_id}/store/",
        asset_id,
        format=format,
        size=size,
    )


def sticker_pack_asset(
    *,
    asset_id: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        "app-assets/710982414301790216/store/",
        asset_id,
        format=format,
        size=size,
    )


def team_icon(
    *,
    team_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"team-icons/{team_id}/", hash, format=format, size=size)


def sticker(
    *,
    sticker_id: SupportsInt,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build("stickers/", str(sticker_id), format=format, size=size)


def role_icon(
    *,
    role_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(f"role-icons/{role_id}/", hash, format=format, size=size)


def guild_scheduled_event_cover(
    *,
    scheduled_event_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guild-events/{scheduled_event_id}/", hash, format=format, size=size
    )


def guild_member_banner(
    *,
    guild_id: SupportsInt,
    user_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guilds/{guild_id}/users/{user_id}/banners/",
        hash,
        format=format,
        size=size,
    )


def guild_tag_badge(
    *,
    guild_id: SupportsInt,
    hash: str,
    format: str | None = None,
    size: VALID_CDN_SIZES = 4096,
) -> str:
    return _build(
        f"guild-tag-badges/{guild_id}/", hash, format=format, size=size
    )
