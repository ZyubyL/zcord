from zcord.models import (
    Application,
    Channel,
    Guild,
    Invite,
    User,
)

INVITE = {
    "type": 0,
    "code": "jvuBeT38",
    "inviter": {
        "id": "852892297661906993",
        "username": "alien",
        "avatar": "05145cc5646fbcba277b6d5ea2030610",
        "discriminator": "0",
        "public_flags": 4194432,
        "banner": None,
        "accent_color": None,
        "global_name": "Alien",
        "avatar_decoration_data": None,
        "primary_guild": None,
    },
    "expires_at": "2023-07-22T18:30:11+00:00",
    "guild": {
        "id": "1046920999469330512",
        "name": "Alien Network",
        "splash": "b40e61f7730b8781b9a551964570e0cc",
        "banner": "a_98d07f130569f17e8352df80c3a2bc2b",
        "description": (
            "Where the 👽s 👽 and sometimes very 👽 things happen 😨."
        ),
        "icon": "66b0f4d96c145970fa9d96ada8afadf3",
        "features": [],
        "verification_level": 2,
        "vanity_url_code": "alien",
        "premium_subscription_count": 14,
        "nsfw_level": 0,
    },
    "channel": {"id": "1057241425793798144", "type": 2, "name": "alien noises"},
    "target_type": 2,
    "target_application": {
        "id": "880218394199220334",
        "name": "Watch Together",
        "icon": "ec48acbad4c32efab4275cb9f3ca3a58",
        "description": (
            "Create and watch a playlist of YouTube videos with your friends. "
            "Your choice to share the remote or not. "
        ),
        "cover_image": "3cc9446876ae9eec6e06ff565703c292",
        "bot": {
            "id": "880218394199220334",
            "username": "Watch Together",
            "avatar": "fe2b7fa334817b0346d57416ad75e93b",
            "discriminator": "5319",
            "public_flags": 0,
            "bot": True,
            "banner": None,
            "accent_color": None,
            "global_name": None,
            "avatar_decoration_data": None,
            "primary_guild": None,
        },
        "bot_public": False,
        "bot_require_code_grant": False,
        "terms_of_service_url": "https://discord.com/terms",
        "privacy_policy_url": "https://discord.com/privacy",
        "verify_key": (
            "e2aaf50fbe2fd9d025ac669035f5efb89099931690fba9dc28efb7eaade7f96d"
        ),
        "flags": 1179648,
        "tags": ["Video Player", "Watch"],
    },
    "approximate_member_count": 100,
    "approximate_presence_count": 99,
}


def test_invite_serialization():
    d = Invite._from_payload(INVITE)
    assert isinstance(d.channel, Channel)
    assert isinstance(d.guild, Guild)
    assert isinstance(d.inviter, User)
    assert isinstance(d.target_application, Application)

    assert d._to_payload() == INVITE
