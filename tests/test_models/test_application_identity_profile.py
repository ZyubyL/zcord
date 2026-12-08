from zcord.enums import DynamicFieldType
from zcord.missing import MISSING
from zcord.models.application_identity_profile import (
    ApplicationIdentityProfile,
    Media,
    ProfileData,
)

DATA = {
    "username": "johndoe123",
    "metadata": None,
    "data": {
        "primary": {
            "season": "Season 3",
            "rank_name": "Silver",
            "rank_image": {
                "url": "https://example.com/assets/rank-images/silver.png"
            },
            "highest_rank": "Platinum",
            "highest_rank_image": {
                "url": "https://example.com/assets/rank-images/platinum.png"
            },
            "featured_played_character": "John Doe",
            "featured_played_character_image": {
                "url": "https://example.com/assets/character-images/john-doe.png"
            },
            "playtime_hours": 69.41,
            "total_wins": 57,
            "current_period_wins": 8,
            "total_games": 100,
            "current_period_games": 10,
            "total_kills": 253,
            "current_period_kills": 35,
            "total_assists": 478,
            "current_period_assists": 68,
            "total_deaths": 561,
            "current_period_deaths": 21,
        },
        "dynamic": [
            {"type": 1, "name": "my_string", "value": "hello"},
            {"type": 2, "name": "my_number", "value": 123.45},
            {
                "type": 3,
                "name": "my_media",
                "value": {"url": "https://example.com/some-media.png"},
            },
        ],
    },
}


def test_appliction_identity_profile_serialization():
    serialized = ApplicationIdentityProfile._from_payload(DATA)
    assert isinstance(serialized.data, ProfileData)
    assert serialized.data.primary is not MISSING
    assert serialized.data.dynamic is not MISSING

    for dynamic in serialized.data.dynamic:
        match dynamic.type:
            case DynamicFieldType.MEDIA:
                assert isinstance(dynamic.value, Media)
            case DynamicFieldType.NUMBER:
                assert isinstance(dynamic.value, float)
            case DynamicFieldType.STRING:
                assert isinstance(dynamic.value, str)

    deserialized = serialized._to_payload()
    assert deserialized == DATA
