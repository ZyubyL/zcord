from typing import Self, SupportsIndex, SupportsInt


def _parse_color(value: SupportsInt | str) -> int:
    if isinstance(value, str):
        raw = value.strip().removeprefix("#")
        if raw.lower().startswith("0x"):
            raw = raw[2:]
        if not raw:
            raise ValueError("color string is empty")
        try:
            parsed = int(raw, 10) if raw.isdecimal() else int(raw, 16)
        except ValueError as e:
            raise ValueError(f"invalid color value '{value!r}'") from e
    elif isinstance(value, (SupportsInt, SupportsIndex)):
        parsed = int(value)
    else:
        raise TypeError(
            f"color value must be int or str, got {type(value).__name__}"
        )
    if parsed not in range(0, 0xFFFFFF):
        raise ValueError(
            f"color value 0x{parsed:06X} out of range(0x000000, 0xFFFFFF)"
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

    @property
    def as_hex(self) -> str:
        """`"#RRGGBB"` format."""
        return f"#{int(self):06X}"

    def __repr__(self) -> str:
        return f"<Color: 0x{self:06X}>"

    def __str__(self) -> str:
        return self.as_hex
