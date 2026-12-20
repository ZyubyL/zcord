from zcord.http.rest import (
    delete_application_identity,
    get_application_identities_by_external_id,
    get_application_identities_by_user_id,
    get_application_identity_profile,
    update_application_identity_profile,
)
from zcord.missing import MISSING
from zcord.models.application_identity_profile import ProfileData
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

PROFILE_PAYLOAD = {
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

IDENTITY_PAYLOAD = {
    "user_id": "80351110224678912",
    "provider_type": "steam",
    "provider_id": "steam",
    "provider_issued_user_id": "76561198012345678",
}


async def test_update_application_identity_profile() -> None:
    transport = MockTransport(None)

    await update_application_identity_profile(
        transport,  # ty: ignore[invalid-argument-type]
        1215413995645968394,
        80351110224678912,
        "76561198012345678",
        username="johndoe123",
        data=ProfileData._from_payload(PROFILE_PAYLOAD["data"]),  # ty: ignore[invalid-argument-type]
    )

    assert transport.last == (
        "PATCH",
        "/applications/1215413995645968394/users/80351110224678912/identities/76561198012345678/profile",
        {"json": {"username": "johndoe123", "data": PROFILE_PAYLOAD["data"]}},
    )


async def test_get_application_identity_profile() -> None:
    transport = MockTransport(PROFILE_PAYLOAD)

    profile = await get_application_identity_profile(
        transport,  # ty: ignore[invalid-argument-type]
        1215413995645968394,
        80351110224678912,
        "76561198012345678",
    )

    assert transport.last == (
        "GET",
        "/applications/1215413995645968394/users/80351110224678912/identities/76561198012345678/profile",
        {},
    )
    assert profile.username == "johndoe123"
    assert profile.data is not None
    assert profile.data.primary is not MISSING
    assert profile.data.primary.season == "Season 3"


async def test_get_application_identities_by_user_id() -> None:
    transport = MockTransport({"identities": [IDENTITY_PAYLOAD]})

    identities = await get_application_identities_by_user_id(
        transport,  # ty: ignore[invalid-argument-type]
        80351110224678912,
        1215413995645968394,
    )

    assert transport.last == (
        "GET",
        "/users/80351110224678912/application-identities/1215413995645968394",
        {},
    )
    assert len(identities) == 1
    assert identities[0].user_id == Snowflake(80351110224678912)
    assert identities[0].provider_type == "steam"
    assert identities[0].provider_issued_user_id == "76561198012345678"


async def test_get_application_identities_by_external_id() -> None:
    transport = MockTransport({"identities": [IDENTITY_PAYLOAD]})

    identities = await get_application_identities_by_external_id(
        transport,  # ty: ignore[invalid-argument-type]
        1215413995645968394,
        "steam",
        "76561198012345678",
        provider_id="steam",
    )

    assert transport.last == (
        "GET",
        "/applications/1215413995645968394/application-identities/steam/76561198012345678",
        {"params": {"provider_id": "steam"}},
    )
    assert len(identities) == 1
    assert identities[0].provider_id == "steam"


async def test_delete_application_identity() -> None:
    transport = MockTransport(None)

    await delete_application_identity(
        transport,  # ty: ignore[invalid-argument-type]
        80351110224678912,
        1215413995645968394,
        "steam",
        "76561198012345678",
        provider_id="steam",
    )

    assert transport.last == (
        "POST",
        "/users/80351110224678912/application-identities/1215413995645968394/steam/76561198012345678/delete",
        {"json": {"provider_id": "steam"}},
    )
