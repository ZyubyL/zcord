from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar, Self, overload

from zcord.api.application_command.enums import ApplicationCommandOptionType
from zcord.api.channel.models import Channel
from zcord.api.component.enums import ComponentType
from zcord.api.component.models import ComponentInteractionResponse
from zcord.api.entitlement.models import Entitlement
from zcord.api.guild.models import Guild, GuildMember
from zcord.api.interaction.enums import InteractionContextType, InteractionType
from zcord.api.message.models import Attachment, Message
from zcord.api.model import Model
from zcord.api.permissons.bitfields import Permission
from zcord.api.permissons.models import Role
from zcord.api.user.models import User
from zcord.missing import MISSING
from zcord.snowflake import Snowflake

if TYPE_CHECKING:
    from collections.abc import Callable

    from zcord.api.application.enums import ApplicationIntegrationType
    from zcord.api.model import Payload


@dataclass(frozen=True, slots=True)
class ApplicationCommandInteractionDataOption(Model):
    name: str
    """Name of the parameter."""

    type: ApplicationCommandOptionType
    """Value of application command option type."""

    value: str | int | float | bool | MISSING = MISSING
    """Value of the option resulting from user input."""

    options: tuple[ApplicationCommandInteractionDataOption, ...] | MISSING = (
        MISSING
    )
    """Present if this option is a group or subcommand."""

    focused: bool | MISSING = MISSING
    """Whether this option is the currently focused option for autocomplete."""

    _transforms: ClassVar[dict[str, Any]] = {
        "type": ApplicationCommandOptionType,
    }


ApplicationCommandInteractionDataOption._transforms["options"] = (
    ApplicationCommandInteractionDataOption
)


def _snowflake_map(
    model: type[Model],
) -> Callable[[dict[str, Any]], dict[Snowflake, Any]]:
    from_payload = model._from_payload

    def load(value: dict[str, Any]) -> dict[Snowflake, Any]:
        return {
            Snowflake(int(key)): from_payload(item)
            for key, item in value.items()
        }

    return load


@dataclass(frozen=True, slots=True)
class ResolvedData(Model):
    """Resolved entities from interaction data."""

    users: dict[Snowflake, User] | MISSING = MISSING
    """IDs and User objects."""

    members: dict[Snowflake, GuildMember] | MISSING = MISSING
    """IDs and Member objects."""

    roles: dict[Snowflake, Role] | MISSING = MISSING
    """IDs and Role objects."""

    channels: dict[Snowflake, Channel] | MISSING = MISSING
    """IDs and Channel objects."""

    messages: dict[Snowflake, Message] | MISSING = MISSING
    """IDs and Message objects."""

    attachments: dict[Snowflake, Attachment] | MISSING = MISSING
    """IDs and Attachment objects."""

    _transforms: ClassVar[dict[str, Any]] = {
        "users": _snowflake_map(User),
        "members": _snowflake_map(GuildMember),
        "roles": _snowflake_map(Role),
        "channels": _snowflake_map(Channel),
        "messages": _snowflake_map(Message),
        "attachments": _snowflake_map(Attachment),
    }


@dataclass(frozen=True, slots=True)
class InteractionData(Model):
    """Base class for interaction data payloads."""


@dataclass(frozen=True, slots=True)
class ApplicationCommandInteractionData(InteractionData):
    id: Snowflake
    """ID of the invoked command."""

    name: str
    """Name of the invoked command."""

    type: int
    """Type of the invoked command."""

    resolved: ResolvedData | MISSING = MISSING
    """Converted users + roles + channels + attachments."""

    options: tuple[ApplicationCommandInteractionDataOption, ...] | MISSING = (
        MISSING
    )
    """Params + value from the user."""

    guild_id: Snowflake | MISSING = MISSING
    """ID of the guild the command is registered to."""

    target_id: Snowflake | MISSING = MISSING
    """ID of the user or message targeted by a user or message command."""

    _transforms: ClassVar[dict[str, Any]] = {
        "id": Snowflake,
        "resolved": ResolvedData,
        "options": ApplicationCommandInteractionDataOption,
        "guild_id": Snowflake,
        "target_id": Snowflake,
    }


@dataclass(frozen=True, slots=True)
class MessageComponentInteractionData(InteractionData):
    custom_id: str
    """Custom ID of the component."""

    component_type: ComponentType
    """Type of the component."""

    values: tuple[str, ...] | MISSING = MISSING
    """Values the user selected in a select menu component."""

    resolved: ResolvedData | MISSING = MISSING
    """Resolved entities from selected options."""

    _transforms: ClassVar[dict[str, Any]] = {
        "component_type": ComponentType,
        "resolved": ResolvedData,
    }


@dataclass(frozen=True, slots=True)
class ModalSubmitInteractionData(InteractionData):
    custom_id: str
    """The custom ID provided for the modal."""

    components: tuple[ComponentInteractionResponse, ...]
    """Values submitted by the user."""

    resolved: ResolvedData | MISSING = MISSING
    """Resolved entities from selected options."""

    _transforms: ClassVar[dict[str, Any]] = {
        "components": ComponentInteractionResponse,
        "resolved": ResolvedData,
    }


_ACID = ApplicationCommandInteractionData

_DATA_BY_TYPE: dict[InteractionType, type[InteractionData]] = {
    InteractionType.APPLICATION_COMMAND: _ACID,
    InteractionType.APPLICATION_COMMAND_AUTOCOMPLETE: _ACID,
    InteractionType.MESSAGE_COMPONENT: MessageComponentInteractionData,
    InteractionType.MODAL_SUBMIT: ModalSubmitInteractionData,
}


@dataclass(frozen=True, slots=True)
class Interaction(Model):
    id: Snowflake
    """ID of the interaction."""

    application_id: Snowflake
    """ID of the application this interaction is for."""

    type: InteractionType
    """Type of interaction."""

    token: str
    """Continuation token for responding to the interaction."""

    version: int
    """Read-only property, always `1`."""

    app_permissions: Permission
    """Bitwise set of permissions the app has in the source location \
    of the interaction."""

    entitlements: tuple[Entitlement, ...]
    """For monetized apps, any entitlements for the invoking user, \
    representing access to premium SKUs."""

    authorizing_integration_owners: dict[ApplicationIntegrationType, Any]
    """Mapping of installation contexts that the interaction was authorized \
    for to related user or guild IDs."""

    attachment_size_limit: int
    """Attachment size limit in bytes."""

    data: InteractionData | MISSING = MISSING
    """Interaction data payload."""

    guild: Guild | MISSING = MISSING
    """Guild that the interaction was sent from."""

    guild_id: Snowflake | MISSING = MISSING
    """Guild that the interaction was sent from."""

    channel: Channel | MISSING = MISSING
    """Channel that the interaction was sent from."""

    channel_id: Snowflake | MISSING = MISSING
    """Channel that the interaction was sent from."""

    member: GuildMember | MISSING = MISSING
    """Guild member data for the invoking user, including permissions."""

    user: User | MISSING = MISSING
    """User object for the invoking user, if invoked in a DM."""

    message: Message | MISSING = MISSING
    """For components or modals triggered by components, \
    the message they were attached to."""

    locale: str | MISSING = MISSING
    """Selected language of the invoking user."""

    guild_locale: str | MISSING = MISSING
    """Guild's preferred locale, if invoked in a guild."""

    context: InteractionContextType | MISSING = MISSING
    """Context where the interaction was triggered from."""

    _transforms: ClassVar[dict[str, Any]] = {
        "id": Snowflake,
        "application_id": Snowflake,
        "type": InteractionType,
        "guild": Guild,
        "guild_id": Snowflake,
        "channel": Channel,
        "channel_id": Snowflake,
        "member": GuildMember,
        "user": User,
        "message": Message,
        "app_permissions": Permission,
        "entitlements": Entitlement,
        "context": InteractionContextType,
    }

    @classmethod
    @overload
    def _from_payload(cls, payload: Payload) -> Self: ...
    @classmethod
    @overload
    def _from_payload(cls, payload: MISSING) -> MISSING: ...
    @classmethod
    def _from_payload(cls, payload: Payload | MISSING) -> Self | MISSING:
        if payload is MISSING:
            return MISSING

        raw_data = payload.get("data", MISSING)
        obj = super()._from_payload(
            {k: v for k, v in payload.items() if k != "data"}
        )
        if obj is MISSING or not isinstance(raw_data, dict):
            return obj

        data_cls = _DATA_BY_TYPE.get(obj.type)
        if data_cls is None:
            return obj

        return obj._copy(data=data_cls._from_payload(raw_data))
