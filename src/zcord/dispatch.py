from __future__ import annotations

from typing import Any

from zcord.api.channel.models import Channel
from zcord.api.gateway.enums import GatewayEvent
from zcord.api.guild.models import Guild
from zcord.api.interaction.models import Interaction
from zcord.api.message.models import Message
from zcord.api.user.models import User
from zcord.cache import Cache, _key
from zcord.missing import MISSING


def dispatch(name: str, data: Any, *, cache: Cache) -> tuple[Any, ...]:
    """Convert a raw gateway dispatch into listener args."""
    handler = _HANDLERS.get(name)
    if handler is None:
        return (data,)
    return handler(data, cache)


def _ready(data: dict[str, Any], cache: Cache) -> tuple[User]:
    _, user = cache.upsert_user(User._from_payload(data["user"]))
    return (user,)


def _guild_create(data: dict[str, Any], cache: Cache) -> tuple[Guild]:
    _, guild = cache.upsert_guild(Guild._from_payload(data))
    for raw in [*data.get("channels", []), *data.get("threads", [])]:
        cache.upsert_channel(Channel._from_payload(raw))
    return (guild,)


def _guild_update(
    data: dict[str, Any], cache: Cache
) -> tuple[Guild | None, Guild]:
    return cache.upsert_guild(Guild._from_payload(data))


def _guild_delete(data: dict[str, Any], cache: Cache) -> tuple[Guild | None]:
    if data.get("unavailable"):
        return (cache.guilds.get(_key(data["id"])),)
    return (cache.remove_guild(data["id"]),)


def _channel_create(data: dict[str, Any], cache: Cache) -> tuple[Channel]:
    _, channel = cache.upsert_channel(Channel._from_payload(data))
    return (channel,)


def _channel_update(
    data: dict[str, Any], cache: Cache
) -> tuple[Channel | None, Channel]:
    return cache.upsert_channel(Channel._from_payload(data))


def _channel_delete(data: dict[str, Any], cache: Cache) -> tuple[Channel]:
    removed = cache.remove_channel(data["id"])
    # NOTE: Luckily Discord does send the Channel object on CHANNEL_DELETE event
    # NOTE: We can at least return that instead of None
    return (removed or Channel._from_payload(data),)


def _message_create(data: dict[str, Any], cache: Cache) -> tuple[Message]:
    _, message = cache.upsert_message(Message._from_payload(data))
    return (message,)


def _message_update(
    data: dict[str, Any], cache: Cache
) -> tuple[Message | None, Message]:
    message = Message._from_payload(data)
    if (
        old := cache.messages.get(_key(message.channel_id, message.id))
    ) is not None and message.tts is not MISSING:
        # NOTE: Discord sends tts=false on MESSAGE_UPDATE
        message = message._copy(tts=old.tts)
    return cache.upsert_message(message)


def _message_delete(
    data: dict[str, Any], cache: Cache
) -> tuple[Message | None]:
    return ((cache.messages.remove(_key(data["channel_id"], data["id"]))),)


def _message_delete_bulk(
    data: dict[str, Any], cache: Cache
) -> tuple[list[Message | None]]:
    channel_id = data["channel_id"]
    return (
        [
            cache.messages.remove(_key(channel_id, message_id))
            for message_id in data.get("ids", [])
        ],
    )


def _interaction_create(
    data: dict[str, Any], cache: Cache
) -> tuple[Interaction]:
    return (Interaction._from_payload(data),)


_HANDLERS: dict[str, Any] = {
    GatewayEvent.READY: _ready,
    GatewayEvent.GUILD_CREATE: _guild_create,
    GatewayEvent.GUILD_UPDATE: _guild_update,
    GatewayEvent.GUILD_DELETE: _guild_delete,
    GatewayEvent.CHANNEL_CREATE: _channel_create,
    GatewayEvent.CHANNEL_UPDATE: _channel_update,
    GatewayEvent.CHANNEL_DELETE: _channel_delete,
    GatewayEvent.MESSAGE_CREATE: _message_create,
    GatewayEvent.MESSAGE_UPDATE: _message_update,
    GatewayEvent.MESSAGE_DELETE: _message_delete,
    GatewayEvent.MESSAGE_DELETE_BULK: _message_delete_bulk,
    GatewayEvent.INTERACTION_CREATE: _interaction_create,
}
