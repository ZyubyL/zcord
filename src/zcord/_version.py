"""Zcord package version info."""

from typing import Literal, NamedTuple

__all__ = ("__version__", "version_info")


class VersionInfo(NamedTuple):
    # NOTE: This project uses mixed Calver: YEAR.FEAT.PATCH(.TAG)
    # NOTE: instead of Semver: MAJOR.MINOR.MICRO
    year: int
    feat: int
    patch: int

    tag: Literal["a", "b", "rc", "dev"] | None = None
    tag_number: int = 0

    @property
    def major(self) -> int:
        return self.year

    @property
    def minor(self) -> int:
        return self.feat

    def as_string(self) -> str:
        v = f"{self.year}.{self.feat}.{self.patch}"
        if self.tag is not None:
            v += f"{self.tag}{self.tag_number}"
        return v

    def __str__(self) -> str:
        return self.as_string()


version_info = VersionInfo(
    year=2026,
    feat=0,
    patch=8,
    tag="dev",
)
__version__ = version_info.as_string()
