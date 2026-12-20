import pytest

from zcord._image_data import ImageData
from zcord.bitfields import ApplicationFlag
from zcord.enums import ApplicationEventWebhookStatus, WebhookEventBodyType
from zcord.http.rest import (
    edit_current_application,
    get_application_activity_instance,
    get_current_application,
    get_current_bot_application_information,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

APPLICATION_PAYLOAD = {
    "id": "1215413995645968394",
    "name": "zcord-test",
    "icon": None,
    "description": "test app",
    "bot_public": True,
    "bot_require_code_grant": False,
    "verify_key": "abc123",
}

ACTIVITY_INSTANCE_PAYLOAD = {
    "application_id": "1215413995645968394",
    "instance_id": (
        "i-1276580072400224306-gc-912952092627435520-912954213460484116"
    ),
    "launch_id": "1276580072400224306",
    "location": {
        "id": "gc-912952092627435520-912954213460484116",
        "kind": "gc",
        "channel_id": "912954213460484116",
        "guild_id": "912952092627435520",
    },
    "users": ["205519959982473217"],
}


async def test_get_current_bot_application_information() -> None:
    transport = MockTransport(APPLICATION_PAYLOAD)

    app = await get_current_bot_application_information(transport)  # ty: ignore[invalid-argument-type]

    assert transport.last == ("GET", "/oauth2/applications/@me", {})
    assert isinstance(app.id, Snowflake)
    assert app.id == 1215413995645968394
    assert app.name == "zcord-test"
    assert app.description == "test app"
    assert app.bot_public is True
    assert app.bot_require_code_grant is False
    assert app.verify_key == "abc123"


async def test_get_current_application() -> None:
    transport = MockTransport(APPLICATION_PAYLOAD)

    app = await get_current_application(transport)  # ty: ignore[invalid-argument-type]

    assert transport.last == ("GET", "/applications/@me", {})
    assert app.id == 1215413995645968394
    assert app.name == "zcord-test"


async def test_edit_current_application() -> None:
    transport = MockTransport(APPLICATION_PAYLOAD)

    app = await edit_current_application(
        transport,  # ty: ignore[invalid-argument-type]
        description="Updated description",
        tags=["rpg", "utility"],
        flags=ApplicationFlag.GATEWAY_PRESENCE_LIMITED,
        icon=ImageData("png", "YWJj"),
        event_webhooks_status=ApplicationEventWebhookStatus.ENABLED,
        event_webhooks_types=[WebhookEventBodyType.APPLICATION_AUTHORIZED],
    )

    assert transport.last == (
        "PATCH",
        "/applications/@me",
        {
            "json": {
                "description": "Updated description",
                "flags": ApplicationFlag.GATEWAY_PRESENCE_LIMITED.value,
                "icon": "data:image/png;base64,YWJj",
                "tags": ["rpg", "utility"],
                "event_webhooks_status": (
                    ApplicationEventWebhookStatus.ENABLED.value
                ),
                "event_webhooks_types": ["APPLICATION_AUTHORIZED"],
            }
        },
    )
    assert app.id == 1215413995645968394


async def test_edit_current_application_rejects_invalid_input() -> None:
    transport = MockTransport(APPLICATION_PAYLOAD)

    with pytest.raises(ValueError, match="only limited intent flags"):
        await edit_current_application(
            transport,  # ty: ignore[invalid-argument-type]
            flags=ApplicationFlag.GATEWAY_PRESENCE,
        )

    with pytest.raises(ValueError, match="up to 5 tags"):
        await edit_current_application(
            transport,  # ty: ignore[invalid-argument-type]
            tags=["a", "b", "c", "d", "e", "f"],
        )

    with pytest.raises(ValueError, match="must be unique"):
        await edit_current_application(
            transport,  # ty: ignore[invalid-argument-type]
            tags=["rpg", "rpg"],
        )

    assert transport.calls == []


async def test_get_application_activity_instance() -> None:
    transport = MockTransport(ACTIVITY_INSTANCE_PAYLOAD)

    instance = await get_application_activity_instance(
        transport,  # ty: ignore[invalid-argument-type]
        1215413995645968394,
        "i-1276580072400224306-gc-912952092627435520-912954213460484116",
    )

    assert transport.last == (
        "GET",
        "/applications/1215413995645968394/activity-instances/"
        "i-1276580072400224306-gc-912952092627435520-912954213460484116",
        {},
    )
    assert instance.application_id == 1215413995645968394
    assert instance.location.channel_id == 912954213460484116
    assert instance.users == (205519959982473217,)
