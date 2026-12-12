from zcord.models import SoundboardSound

DEFAULT_SOUNDBOARD_SOUND = {
    "name": "quack",
    "sound_id": "1",
    "volume": 1.0,
    "emoji_id": None,
    "emoji_name": "🦆",
    "available": None,
}


def test_default_soundboard_sound_serialization():
    d = SoundboardSound._from_payload(DEFAULT_SOUNDBOARD_SOUND)

    assert d._to_payload() == DEFAULT_SOUNDBOARD_SOUND


GUILD_SOUNDBOARD_SOUND = {
    "name": "Yay",
    "sound_id": "1106714396018884649",
    "volume": 1,
    "emoji_id": "989193655938064464",
    "emoji_name": None,
    "guild_id": "613425648685547541",
    "available": True,
}


def test_guild_soundboard_sound_serialization():
    d = SoundboardSound._from_payload(GUILD_SOUNDBOARD_SOUND)

    assert d._to_payload() == GUILD_SOUNDBOARD_SOUND
