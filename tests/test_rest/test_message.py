import pytest

from zcord.http.rest import get_channel_message, get_channel_messages
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

_MESSAGE = {
    "id": "1",
    "channel_id": "2",
    "author": {
        "id": "3",
        "username": "alice",
        "discriminator": "0",
        "avatar": None,
    },
    "content": "hello",
    "timestamp": "2025-01-01T00:00:00+00:00",
    "edited_timestamp": None,
    "tts": False,
    "mention_everyone": False,
    "mentions": [],
    "mention_roles": [],
    "attachments": [],
    "embeds": [],
    "pinned": False,
    "type": 0,
}


async def test_get_channel_messages() -> None:
    transport = MockTransport([_MESSAGE])

    messages = await get_channel_messages(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        before=Snowflake(10),
        limit=25,
    )

    assert transport.last == (
        "GET",
        "/channels/2/messages",
        {"params": {"before": "10", "limit": 25}},
    )
    assert len(messages) == 1
    assert messages[0].id == Snowflake(1)
    assert messages[0].content == "hello"


async def test_get_channel_messages_validation() -> None:
    transport = MockTransport([])

    with pytest.raises(ValueError, match="mutually exclusive"):
        await get_channel_messages(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            before=1,
            after=2,
        )

    with pytest.raises(ValueError, match="limit"):
        await get_channel_messages(
            transport,  # ty: ignore[invalid-argument-type]
            2,
            limit=101,
        )


async def test_get_channel_message() -> None:
    transport = MockTransport(_MESSAGE)

    await get_channel_message(
        transport,  # ty: ignore[invalid-argument-type]
        2,
        1,
    )

    assert transport.last == (
        "GET",
        "/channels/2/messages/1",
        {},
    )
