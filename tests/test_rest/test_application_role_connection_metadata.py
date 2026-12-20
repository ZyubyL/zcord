from zcord.enums import ApplicationRoleConnectionMetadataType, Locale
from zcord.http.rest import get_application_role_connection_metadata_records
from zcord.missing import MISSING

from .mock_transport import MockTransport

METADATA_PAYLOAD = {
    "type": 3,
    "key": "zcord",
    "name": "zcord library",
    "name_localizations": {
        "en-US": "Zcord library",
        "vi": "Thư viện Zcord",
    },
    "description": "A Discord API wrapper",
    "description_localizations": {
        "en-US": "A Discord API wrapper",
        "vi": "Thư viện hỗ trợ API của Discord",
    },
}


async def test_get_application_role_connection_metadata_records() -> None:
    transport = MockTransport([METADATA_PAYLOAD])

    records = await get_application_role_connection_metadata_records(
        transport,  # ty: ignore[invalid-argument-type]
        1215413995645968394,
    )

    assert transport.last == (
        "GET",
        "/applications/1215413995645968394/role-connections/metadata",
        {},
    )
    assert len(records) == 1
    record = records[0]
    assert record.type == ApplicationRoleConnectionMetadataType.INTEGER_EQUAL
    assert record.key == "zcord"
    assert record.name == "zcord library"
    assert record.name_localizations is not MISSING
    assert record.name_localizations[Locale.VIETNAMESE] == "Thư viện Zcord"
