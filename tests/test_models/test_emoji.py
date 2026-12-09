from zcord.models import Emoji, User
from zcord.models.emoji import is_unicode_emoji

EMOJI = {
    "id": "41771983429993937",
    "name": "LUL",
    "roles": [
        "41771983429993000",
        "41771983429993111",
    ],
    "user": {
        "username": "Luigi",
        "discriminator": "0002",
        "id": "96008815106887111",
        "avatar": "5500909a3274e1812beb4e8de6631111",
        "public_flags": 131328,
    },
    "require_colons": True,
    "managed": False,
    "animated": False,
}


def test_emoji_serialization_is_unicode_emoji():
    serialized = Emoji._from_payload(EMOJI)
    assert isinstance(serialized.user, User)
    assert serialized.name is not None
    assert is_unicode_emoji(serialized.name) is False

    deserialized = serialized._to_payload()
    assert deserialized == EMOJI


UNICODE_EMOJI = {
    "id": None,
    "name": "🔥",
}


def test_unicode_emoji_serialization_to_string():
    serialized = Emoji._from_payload(UNICODE_EMOJI)
    assert serialized.to_string() == UNICODE_EMOJI["name"]

    deserialized = serialized._to_payload()
    assert deserialized == UNICODE_EMOJI


CUSTOM_EMOJI = {
    "id": "41771983429993937",
    "name": "LUL",
    "animated": True,
}


def test_custom_emoji_serialization_from_string():
    serialized = Emoji._from_payload(CUSTOM_EMOJI)
    emoji = f"<a:{CUSTOM_EMOJI['name']}:{CUSTOM_EMOJI['id']}>"
    assert Emoji.from_string(emoji) == serialized

    deserialized = serialized._to_payload()
    assert deserialized == CUSTOM_EMOJI
