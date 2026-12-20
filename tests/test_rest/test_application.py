from zcord.http.rest import get_current_bot_application_information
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
