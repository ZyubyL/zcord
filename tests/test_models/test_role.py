from zcord.models import Role, RoleTags

ROLE = {
    "id": "41771983423143936",
    "name": "WE DEM BOYZZ!!!!!!",
    "color": 3447003,
    "colors": {
        "primary_color": 3447003,
        "secondary_color": None,
        "tertiary_color": None,
    },
    "hoist": True,
    "icon": "cf3ced8600b777c9486c6d8d84fb4327",
    "unicode_emoji": None,
    "position": 1,
    "permissions": "66321471",
    "managed": False,
    "mentionable": False,
    "flags": 0,
    "tags": {
        "integration_id": "1055934248995000390",
        "premium_subscriber": None,
    },
}


def test_role_serialization():
    d = Role._from_payload(ROLE)
    assert isinstance(d.tags, RoleTags)
    assert d.tags.premium_subscriber is True
    assert d.tags.available_for_purchase is False
    assert d.tags.guild_connections is False

    assert d._to_payload() == ROLE
