from zcord.enums import WebhookType
from zcord.models import Channel, Guild, User, Webhook

INCOMING_WEBHOOK = {
    "name": "test webhook",
    "type": 1,
    "channel_id": "199737254929760256",
    "token": (
        "3d89bb7572e0fb30d8128367b3b1b44fecd1726de135cbe28a41f8b2f777c372ba2939e72279b94526ff5d1bd4358d65cf11"
    ),
    "avatar": None,
    "guild_id": "199737254929760256",
    "id": "223704706495545344",
    "application_id": None,
    "user": {
        "username": "test",
        "discriminator": "7479",
        "id": "190320984123768832",
        "avatar": "b004ec1740a63ca06ae2e14c5cee11f3",
        "public_flags": 131328,
    },
}


def test_incoming_webhook_serialization():
    d = Webhook._from_payload(INCOMING_WEBHOOK)
    assert d.type == WebhookType.INCOMING
    assert isinstance(d.user, User)

    assert d._to_payload() == INCOMING_WEBHOOK


CHANNEL_FOLLOWER_WEBHOOK = {
    "type": 2,
    "id": "752831914402115456",
    "name": "Guildy name",
    "avatar": "bb71f469c158984e265093a81b3397fb",
    "channel_id": "561885260615255432",
    "guild_id": "56188498421443265",
    "application_id": None,
    "source_guild": {
        "id": "56188498421476534",
        "name": "Guildy name",
        "icon": "bb71f469c158984e265093a81b3397fb",
    },
    "source_channel": {"id": "5618852344134324", "name": "announcements"},
    "user": {
        "username": "test",
        "discriminator": "7479",
        "id": "190320984123768832",
        "avatar": "b004ec1740a63ca06ae2e14c5cee11f3",
        "public_flags": 131328,
    },
}


def test_channel_follower_webhook_serialization():
    d = Webhook._from_payload(CHANNEL_FOLLOWER_WEBHOOK)
    assert d.type == WebhookType.CHANNEL_FOLLOWER
    assert isinstance(d.user, User)
    assert isinstance(d.source_channel, Channel)
    assert isinstance(d.source_guild, Guild)

    assert d._to_payload() == CHANNEL_FOLLOWER_WEBHOOK


APPLICATION_WEBHOOK = {
    "type": 3,
    "id": "658822586720976555",
    "name": "Clyde",
    "avatar": "689161dc90ac261d00f1608694ac6bfd",
    "channel_id": None,
    "guild_id": None,
    "application_id": "658822586720976555",
}


def test_application_webhook_serialization():
    d = Webhook._from_payload(APPLICATION_WEBHOOK)
    assert d.type == WebhookType.APPLICATION

    assert d._to_payload() == APPLICATION_WEBHOOK
