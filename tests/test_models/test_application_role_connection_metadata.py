from zcord.enums import Locale
from zcord.missing import MISSING
from zcord.models import (
    ApplicationRoleConnectionMetadata,
)

DATA = {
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


def test_application_role_connection_metadata_serialization():
    d = ApplicationRoleConnectionMetadata._from_payload(DATA)
    assert d.name_localizations is not MISSING
    assert (
        d.name_localizations[Locale.VIETNAMESE]
        == DATA["name_localizations"]["vi"]  # ty: ignore[invalid-argument-type, not-subscriptable]
    )

    assert d._to_payload() == DATA
