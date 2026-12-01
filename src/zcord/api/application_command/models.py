from __future__ import annotations

from dataclasses import dataclass
from typing import Any, ClassVar

from src.zcord.api.application.enums import ApplicationIntegrationType
from src.zcord.api.channel.enums import ChannelType
from src.zcord.api.interaction.enums import InteractionContextType
from zcord.api.application_command.enums import (
    ApplicationCommandOptionType,
    ApplicationCommandType,
    EntryPointCommandHandlerType,
)
from zcord.api.model import Model
from zcord.missing import MISSING
from zcord.snowflake import Snowflake


@dataclass(frozen=True, slots=True)
class ApplicationCommandOptionChoice(Model):
    name: str
    """1-100 character choice name."""

    value: str | int | float
    """Value for the choice, up to 100 characters if string."""

    name_localizations: dict[str, str] | None | MISSING = MISSING
    """Localization dictionary for the name field. \
    Values follow the same restrictions as name"""


@dataclass(frozen=True, slots=True)
class ApplicationCommandOption(Model):
    type: ApplicationCommandOptionType
    """Type of option."""

    name: str
    """1-32 character name."""

    description: str
    """1-100 character description."""

    name_localizations: dict[str, str] | None | MISSING = MISSING
    """Localization dictionary for the name field. \
    Values follow the same restrictions as name."""

    description_localizations: dict[str, str] | None | MISSING = MISSING
    """Localization dictionary for the description field. \
    Values follow the same restrictions as description."""

    required: bool | MISSING = MISSING
    """Whether the parameter is required or optional, default false."""

    choices: tuple[ApplicationCommandOptionChoice] | MISSING = MISSING
    """Choices for the user to pick from, max 25."""

    options: tuple[ApplicationCommandOption, ...] | MISSING = MISSING
    """If the option is a subcommand or subcommand group type, \
    these nested options will be the parameters or subcommands respectively; \
    up to 25."""

    channel_types: tuple[ChannelType] | MISSING = MISSING
    """The channels shown will be restricted to these types."""

    min_value: int | float | MISSING = MISSING
    """The minimum value permitted."""

    max_value: int | float | MISSING = MISSING
    """The maximum value permitted."""

    min_length: int | MISSING = MISSING
    """The minimum allowed length (minimum of 0, maximum of 6000)."""

    max_length: int | MISSING = MISSING
    """The maximum allowed length (minimum of 1, maximum of 6000)."""

    autocomplete: bool | MISSING = MISSING
    """If autocomplete interactions are enabled for this option."""

    file_types: tuple[str, ...] | MISSING = MISSING
    """File types to filter for; can be image, video, audio, \
    or any dot-prefixed extension such as .pdf; max 10."""

    _transforms: ClassVar[dict[str, Any]] = {
        "type": ApplicationCommandOptionType,
        "choices": ApplicationCommandOptionChoice,
        "channel_types": ChannelType,
    }


ApplicationCommandOption._transforms["options"] = ApplicationCommandOption


@dataclass(frozen=True, slots=True)
class ApplicationCommand(Model):
    id: Snowflake
    """Unique ID of command."""

    application_id: Snowflake
    """ID of the parent application."""

    name: str
    """Name of command, 1-32 characters."""

    description: str
    """Description for CHAT_INPUT and PRIMARY_ENTRY_POINT commands, \
    1-100 characters. Empty string for USER and MESSAGE commands."""

    version: Snowflake
    """Autoincrementing version identifier updated during substantial \
    record changes."""

    type: ApplicationCommandType | MISSING = MISSING
    """Type of command, defaults to [`ApplicationCommandType.CHAT_INPUT`][]."""

    guild_id: Snowflake | MISSING = MISSING
    """Guild ID of the command, if not global."""

    name_localizations: dict[str, str] | None | MISSING = MISSING
    """Localization dictionary for name field. \
    Values follow the same restrictions as name."""

    description_localizations: dict[str, str] | None | MISSING = MISSING
    """Localization dictionary for description field. \
    Values follow the same restrictions as description."""

    options: tuple[ApplicationCommandOption] | MISSING = MISSING
    """Parameters for the command, max of 25."""

    default_member_permissions: str | None = None
    """Set of permissions represented as a bit set."""

    nsfw: bool | MISSING = MISSING
    """Indicates whether the command is age-restricted, defaults to False."""

    integration_types: tuple[ApplicationIntegrationType] | MISSING = MISSING
    """Installation contexts where the command is available, \
    only for globally-scoped commands. \
    Defaults to your app's configured contexts."""

    contexts: tuple[InteractionContextType] | None | MISSING = MISSING
    """Interaction context(s) where the command can be used, \
    only for globally-scoped commands."""

    handler: EntryPointCommandHandlerType | MISSING = MISSING
    """Determines whether the interaction is handled by the app's \
    interactions handler or by Discord."""

    _transforms: ClassVar[dict[str, Any]] = {
        "id": Snowflake,
        "application_id": Snowflake,
        "version": Snowflake,
        "type": ApplicationCommandType,
        "guild_id": Snowflake,
        "options": ApplicationCommandOption,
        "integration_types": ApplicationIntegrationType,
        "contexts": InteractionContextType,
        "handler": EntryPointCommandHandlerType,
    }
