from zcord.models import Lobby

LOBBY = {
    "id": "96008815106887111",
    "application_id": "41771983429993937",
    "metadata": {"topic": "we need more redstone"},
    "members": [
        {
            "id": "41771983429993000",
            "metadata": None,
            "flags": 1,
            "additional_name": "Twindly Shimmerleaf",
        }
    ],
}


def test_lobby_serialization():
    serialized = Lobby._from_payload(LOBBY)

    deserialized = serialized._to_payload()
    assert deserialized == LOBBY
