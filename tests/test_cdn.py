import pytest

from zcord import _cdn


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
    index_no_discriminator = (1234567890 >> 22) % 6
    index_disciminator = 1234 % 5

    assert _cdn.default_user_avatar(user_id=1234567890).endswith(
        f"/embed/avatars/{index_no_discriminator}.png?size=4096"
    )
    assert _cdn.default_user_avatar(user_id=1, discriminator="1234").endswith(
        f"/embed/avatars/{index_disciminator}.png?size=4096"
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
