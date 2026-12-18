import pytest

from zcord._color import Color


def test_color_accepts_formats():
    assert isinstance(Color(0x1E1E2E), Color) and (
        type(Color(0x1E1E2E))
        is type(Color(1973806))
        is type(Color("1973806"))
        is type(Color("0x1E1E2E"))
        is type(Color("#1E1E2E"))
        is type(Color.from_hex("#1E1E2E"))
        is type(Color.from_hex("0x1E1E2E"))
    )
    assert (
        Color(0x1E1E2E)
        == Color(1973806)
        == Color("1973806")
        == Color("0x1E1E2E")
        == Color("#1E1E2E")
        == Color.from_hex("#1E1E2E")
        == Color.from_hex("0x1E1E2E")
    )


def test_color_hex_digits_only_prefix():
    assert Color("#123456") == 0x123456
    assert Color("0x123456") == 0x123456


def test_color_boundary():
    assert Color(0xFFFFFF) == 0xFFFFFF
    assert Color(0x000000) == 0x000000


def test_color_rejects_out_of_range_and_fractional():
    with pytest.raises(ValueError):
        Color(0x1000000)
    with pytest.raises(TypeError):
        Color(6.7)


def test_color_from_hex_preserves_digits_only():
    assert Color.from_hex("123456") == 0x123456
    assert Color.from_hex("123456").as_hex == "#123456"
