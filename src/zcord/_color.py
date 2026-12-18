from typing import Self, SupportsIndex, SupportsInt


def _parse_color(value: SupportsInt | str, *, hex_only: bool = False) -> int:
    if isinstance(value, str):
        raw = value.strip()
        hex_prefixed = raw.startswith("#") or raw[:2].lower() == "0x"
        raw = raw.removeprefix("#")
        if raw[:2].lower() == "0x":
            raw = raw[2:]
        if not raw:
            raise ValueError("color string is empty")
        base = 16 if (hex_only or hex_prefixed or not raw.isdecimal()) else 10
        try:
            parsed = int(raw, base)
        except ValueError as e:
            raise ValueError(f"invalid color value '{value!r}'") from e
    elif isinstance(value, float):
        raise TypeError("color value must be int or str, got float")
    elif isinstance(value, (SupportsInt, SupportsIndex)):
        parsed = int(value)
    else:
        raise TypeError(
            f"color value must be int or str, got {type(value).__name__}"
        )
    if not 0 <= parsed <= 0xFFFFFF:
        raise ValueError(
            f"color value 0x{parsed:06X} out of range (0x000000..0xFFFFFF)"
        )
    return parsed


class Color(int):
    """Friendly helper class for Discord API color.

    Examples:
        All of them result in the same Color object.

        ```py
        Color(0x1E1E2E)    # Hexadecimal representation
        Color(1973806)     # Integer literal
        Color("1973806")   # Integer literal but str
        Color("0x1E1E2E")  # Hexadecimal but str
        Color("1E1E2E")    # Hexedecimal but str without '0x' prefix
        ```
    """

    __slots__ = ()

    def __new__(cls, value: SupportsInt | str) -> Self:
        return int.__new__(cls, _parse_color(value))

    @classmethod
    def from_hex(cls, value: SupportsInt | str) -> Self:
        """Parse a hex-encoded color string."""
        return int.__new__(cls, _parse_color(value, hex_only=True))

    @property
    def as_hex(self) -> str:
        """`"#RRGGBB"` format."""
        return f"#{int(self):06X}"

    def __repr__(self) -> str:
        return f"<Color: 0x{self:06X}>"

    def __str__(self) -> str:
        return self.as_hex
