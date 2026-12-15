import pytest

from zcord import _cdn
from zcord.enums import StickerFormatType
from zcord.models import Guild, Sticker, StickerPack


@pytest.mark.parametrize(
    ("asset_hash", "ext", "size", "expected_ext", "expected_size"),
    [
        pytest.param(
            "a_abc",
            ".webp",
            128,
            ".webp",
            128,
            id="everything-preserved",
        ),
        pytest.param(
            "a_abc",
            None,
            None,
            ".gif",
            4096,
            id="animated-none-none-to-gif-4096",
        ),
        pytest.param(
            "abc",
            None,
            None,
            ".png",
            4096,
            id="static-none-none-to-png-4096",
        ),
        pytest.param(
            "a_abc",
            ".avif",
            256,
            ".avif",
            256,
            id="animated-avif-has-trailing-animated-param",
        ),
    ],
)
def test_cdn(asset_hash, ext, size, expected_ext, expected_size):
    kwargs = {"guild_id": 1, "asset_hash": asset_hash, "ext": ext}
    if size:
        kwargs["size"] = size
    url = _cdn.guild_icon(**kwargs)  # ty: ignore[invalid-argument-type]
    expected = f"https://cdn.discordapp.com/icons/1/{asset_hash}{expected_ext}?size={expected_size}"
    if expected_ext in (".avif", ".webp"):
        expected += "&animated=true"
    assert url == expected


def test_cdn_guards():
    with pytest.raises(ValueError, match=r"ext must be one of.*found '\.no'"):
        _cdn.guild_icon(guild_id=1, asset_hash="a_abc", ext="no")
    with pytest.raises(ValueError, match=r"size must be one of.*found '67'"):
        _cdn.guild_icon(guild_id=1, asset_hash="a_abc", size=67)  # ty: ignore[invalid-argument-type]


def test_default_user_avatar():
    index_no_discriminator = (123456789 >> 22) % 6
    index_discriminator = 1234 % 5

    assert _cdn.default_user_avatar(user_id=123456789).endswith(
        f"/embed/avatars/{index_no_discriminator}.png?size=4096"
    )
    assert _cdn.default_user_avatar(user_id=1, discriminator="1234").endswith(
        f"/embed/avatars/{index_discriminator}.png?size=4096"
    )


def test_custom_emoji_animated_default():
    url = _cdn.custom_emoji(emoji_id=1, animated=True)
    assert url.endswith("/emojis/1.gif?size=4096")


def test_webp_gets_animated_param():
    url = _cdn.user_avatar(user_id=1, asset_hash="abc", ext="webp")
    assert url.endswith(".webp?size=4096&animated=true")


def test_endpoint_format_rules():
    with pytest.raises(ValueError, match=r"ext must be one of"):
        _cdn.guild_splash(guild_id=1, asset_hash="abc", ext=".gif")
    url = _cdn.guild_splash(guild_id=1, asset_hash="a_abc")
    assert url == "https://cdn.discordapp.com/splashes/1/a_abc.png?size=4096"


def test_sticker_gif_uses_media_host():
    assert _cdn.sticker(sticker_id=1, ext=".gif") == (
        "https://media.discordapp.net/stickers/1.gif?size=4096"
    )


def test_sticker_url_defaults_from_format():
    apng = Sticker._from_payload(
        {
            "id": "1",
            "name": "s",
            "description": None,
            "tags": "t",
            "type": 2,
            "format_type": StickerFormatType.APNG,
        }
    )
    assert apng.url() == "https://cdn.discordapp.com/stickers/1.png?size=4096"

    pack = StickerPack._from_payload(
        {
            "id": "10",
            "stickers": [],
            "name": "p",
            "sku_id": "20",
            "description": "d",
            "banner_asset_id": "99",
        }
    )
    assert pack.url() == (
        "https://cdn.discordapp.com/app-assets/710982414301790216/store/99.png?size=4096"
    )
    no_banner = StickerPack._from_payload(
        {
            "id": "10",
            "stickers": [],
            "name": "p",
            "sku_id": "20",
            "description": "d",
        }
    )
    assert no_banner.url() is None


def test_guild_icon_url_falls_back_to_icon_hash():

    guild = Guild._from_payload(
        {
            "id": "1",
            "name": "g",
            "icon": None,
            "icon_hash": "abc",
            "owner_id": "2",
            "afk_timeout": 60,
            "verification_level": 0,
            "default_message_notifications": 0,
            "explicit_content_filter": 0,
            "roles": [],
            "emojis": [],
            "features": [],
            "mfa_level": 0,
            "system_channel_flags": 0,
            "premium_tier": 0,
            "preferred_locale": "en-US",
            "nsfw_level": 0,
            "premium_progress_bar_enabled": False,
        }
    )
    assert guild.icon_url() == (
        "https://cdn.discordapp.com/icons/1/abc.png?size=4096"
    )
    assert guild.icon_url(ext=".gif") == (
        "https://cdn.discordapp.com/icons/1/abc.gif?size=4096"
    )

    no_icon = Guild._from_payload(
        {
            "id": "1",
            "name": "g",
            "icon": None,
            "owner_id": "2",
            "afk_timeout": 60,
            "verification_level": 0,
            "default_message_notifications": 0,
            "explicit_content_filter": 0,
            "roles": [],
            "emojis": [],
            "features": [],
            "mfa_level": 0,
            "system_channel_flags": 0,
            "premium_tier": 0,
            "preferred_locale": "en-US",
            "nsfw_level": 0,
            "premium_progress_bar_enabled": False,
        }
    )
    assert no_icon.icon_url() is None
