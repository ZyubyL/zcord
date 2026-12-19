from zcord.missing import MISSING
from zcord.models import ActivityInstance, ActivityLocation, Application, User

APPLICATION = {
    "bot_public": True,
    "bot_require_code_grant": False,
    "cover_image": "31deabb7e45b6c8ecfef77d2f99c81a5",
    "description": "Test",
    "flags": 8192,
    "flags_new": "8192",
    "guild_id": "290926798626357260",
    "icon": None,
    "id": "172150183260323840",
    "integration_types_config": {
        "0": {
            "oauth2_install_params": {
                "scopes": ["applications.commands", "bot"],
                "permissions": "2048",
            }
        },
        "1": {
            "oauth2_install_params": {
                "scopes": ["applications.commands"],
                "permissions": "0",
            }
        },
    },
    "name": "Baba O-Riley",
    "interactions_endpoint_url": None,
    "role_connections_verification_url": None,
    "event_webhooks_url": None,
    "event_webhooks_status": 1,
    "owner": {
        "avatar": None,
        "discriminator": "1738",
        "flags": 1024,
        "id": "172150183260323840",
        "username": "i own a bot",
    },
    "primary_sku_id": "172150183260323840",
    "slug": "test",
    "team": {
        "name": "A team",
        "icon": "dd9b7dcfdf5351b9c3de0fe167bacbe1",
        "id": "531992624043786253",
        "owner_user_id": "511972282709709995",
        "members": [
            {
                "membership_state": 2,
                "permissions": ["*"],
                "team_id": "531992624043786253",
                "user": {
                    "avatar": "d9e261cd35999608eb7e3de1fae3688b",
                    "discriminator": "0001",
                    "id": "511972282709709995",
                    "username": "Mr Owner",
                },
            }
        ],
    },
    "verify_key": (
        "1e0a356058d627ca38a5c8c9648818061d49e49bd9da9e3ab17d98ad4d6bg2u8"
    ),
}


def test_application_serialize():
    d = Application._from_payload(APPLICATION)
    assert d.integration_types_config is not MISSING
    assert isinstance(d.owner, User)

    assert d._to_payload() == APPLICATION


ACTIVITY_INSTANCE = {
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


def test_activity_instance_serialize():
    d = ActivityInstance._from_payload(ACTIVITY_INSTANCE)
    assert isinstance(d.location, ActivityLocation)

    assert d._to_payload() == ACTIVITY_INSTANCE
