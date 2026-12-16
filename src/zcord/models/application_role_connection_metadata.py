"""https://docs.discord.com/developers/resources/application-role-connection-metadata"""

from dataclasses import dataclass
from typing import ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.base import Model


@dataclass(frozen=True, slots=True, kw_only=True)
class ApplicationRoleConnectionMetadata(Model):
    """A representation of role connection metadata for an \
    [`Application`][zcord.models.Application].

    [Official docs](https://docs.discord.com/developers/resources/application-role-connection-metadata#application-role-connection-metadata-object-application-role-connection-metadata-structure)
    """

    type: enums.ApplicationRoleConnectionMetadataType
    """Type of metadata value."""

    key: str
    """Dictionary key for the metadata field."""

    name: str
    """Name of the metadata field."""

    name_localizations: dict[enums.Locale | str, str] | MISSING = MISSING
    """Translations of the name."""

    description: str
    """Description of the metadata field."""

    description_localizations: dict[enums.Locale | str, str] | MISSING = MISSING
    """Translations of the description."""

    _transforms: ClassVar = {
        "type": enums.ApplicationRoleConnectionMetadataType,
    }
