from zcord.models import (
    Ban,
    Guild,
    GuildOnboarding,
    GuildPreview,
    GuildWidget,
    PromptOption,
    User,
    WelcomeScreen,
    WelcomeScreenChannel,
)
from zcord.models.emoji import Emoji

GUILD_PREVIEW = {
    "id": "197038439483310086",
    "name": "Discord Testers",
    "icon": "f64c482b807da4f539cff778d174971c",
    "splash": None,
    "discovery_splash": None,
    "emojis": [],
    "features": [
        "DISCOVERABLE",
        "VANITY_URL",
        "ANIMATED_ICON",
        "INVITE_SPLASH",
        "NEWS",
        "COMMUNITY",
        "BANNER",
        "VERIFIED",
        "MORE_EMOJI",
    ],
    "approximate_member_count": 60814,
    "approximate_presence_count": 20034,
    "description": "The official place to report Discord Bugs!",
    "stickers": [],
}


def test_guild_preview_serialization():
    d = GuildPreview._from_payload(GUILD_PREVIEW)

    assert d._to_payload() == GUILD_PREVIEW


GUILD = {
    "id": "197038439483310086",
    "name": "Discord Testers",
    "icon": "f64c482b807da4f539cff778d174971c",
    "description": "The official place to report Discord Bugs!",
    "splash": None,
    "discovery_splash": None,
    "features": [
        "ANIMATED_ICON",
        "VERIFIED",
        "NEWS",
        "VANITY_URL",
        "DISCOVERABLE",
        "MORE_EMOJI",
        "INVITE_SPLASH",
        "BANNER",
        "COMMUNITY",
    ],
    "emojis": [],
    "banner": "9b6439a7de04f1d26af92f84ac9e1e4a",
    "owner_id": "73193882359173120",
    "application_id": None,
    "region": None,
    "afk_channel_id": None,
    "afk_timeout": 300,
    "system_channel_id": None,
    "widget_enabled": True,
    "widget_channel_id": None,
    "verification_level": 3,
    "roles": [],
    "default_message_notifications": 1,
    "mfa_level": 1,
    "explicit_content_filter": 2,
    "max_presences": 40000,
    "max_members": 250000,
    "vanity_url_code": "discord-testers",
    "premium_tier": 3,
    "premium_subscription_count": 33,
    "system_channel_flags": 0,
    "preferred_locale": "en-US",
    "rules_channel_id": "441688182833020939",
    "public_updates_channel_id": "281283303326089216",
    "safety_alerts_channel_id": "281283303326089216",
}


def test_guild_serialization():
    d = Guild._from_payload(GUILD)

    assert d._to_payload() == GUILD


GUILD_WIDGET = {
    "id": "290926798626999250",
    "name": "Test Server",
    "instant_invite": "https://discord.com/invite/abcdefg",
    "channels": [
        {"id": "705216630279993882", "name": "elephant", "position": 2},
        {"id": "669583461748992190", "name": "groovy-music", "position": 1},
    ],
    "members": [
        {
            "id": "0",
            "username": "1234",
            "discriminator": "0000",
            "avatar": None,
            "status": "online",
            "avatar_url": "https://cdn.discordapp.com/widget-avatars/FfvURgcr3Za92K3JtoCppqnYMppMDc5B-Rll74YrGCU/C-1DyBZPQ6t5q2RuATFuMFgq0_uEMZVzd_6LbGN_uJKvZflobA9diAlTjhf6CAESLLeTuu4dLuHFWOb_PNLteooNfhC4C6k5QgAGuxEOP12tVVVCvX6t64k14PMXZrGTDq8pWZhukP40Wg",
        }
    ],
    "presence_count": 1,
}


def test_guild_widget_serialization():
    d = GuildWidget._from_payload(GUILD_WIDGET)
    assert isinstance(d.members, tuple)
    for member in d.members:
        assert isinstance(member, User)

    assert d._to_payload() == GUILD_WIDGET


BAN = {
    "reason": "mentioning b1nzy",
    "user": {
        "username": "Mason",
        "discriminator": "9999",
        "id": "53908099506183680",
        "avatar": "a_bab14f271d565501444b2ca3be944b25",
        "public_flags": 131141,
    },
}


def test_ban_serialization():
    d = Ban._from_payload(BAN)
    assert isinstance(d.user, User)

    assert d._to_payload() == BAN


WELCOME_SCREEN = {
    "description": (
        "Discord Developers is a place to learn about Discord's API, "
        "bots, and SDKs and integrations. "
        "This is NOT a general Discord support server."
    ),
    "welcome_channels": [
        {
            "channel_id": "697138785317814292",
            "description": "Follow for official Discord API updates",
            "emoji_id": None,
            "emoji_name": "📡",
        },
        {
            "channel_id": "697236247739105340",
            "description": "Get help with Bot Verifications",
            "emoji_id": None,
            "emoji_name": "📸",
        },
        {
            "channel_id": "697489244649816084",
            "description": "Create amazing things with Discord's API",
            "emoji_id": None,
            "emoji_name": "🔬",
        },
        {
            "channel_id": "613425918748131338",
            "description": "Integrate Discord into your game",
            "emoji_id": None,
            "emoji_name": "🎮",
        },
        {
            "channel_id": "646517734150242346",
            "description": "Find more places to help you on your quest",
            "emoji_id": None,
            "emoji_name": "🔦",
        },
    ],
}


def test_welcome_screen_serialization():
    d = WelcomeScreen._from_payload(WELCOME_SCREEN)
    assert isinstance(d.welcome_channels, tuple)
    for channel in d.welcome_channels:
        assert isinstance(channel, WelcomeScreenChannel)

    assert d._to_payload() == WELCOME_SCREEN


GUILD_ONBOARDING = {
    "guild_id": "960007075288915998",
    "prompts": [
        {
            "id": "1067461047608422473",
            "title": "What do you want to do in this community?",
            "options": [
                {
                    "id": "1067461047608422476",
                    "title": "Chat with Friends",
                    "description": "",
                    "emoji": {
                        "id": "1070002302032826408",
                        "name": "chat",
                        "animated": False,
                    },
                    "role_ids": [],
                    "channel_ids": ["962007075288916001"],
                },
                {
                    "id": "1070004843541954678",
                    "title": "Get Gud",
                    "description": "We have excellent teachers!",
                    "emoji": {"id": None, "name": "😀", "animated": False},
                    "role_ids": ["982014491980083211"],
                    "channel_ids": [],
                },
            ],
            "single_select": False,
            "required": False,
            "in_onboarding": True,
            "type": 0,
        }
    ],
    "default_channel_ids": [
        "998678771706110023",
        "998678693058719784",
        "1070008122577518632",
        "998678764340912138",
        "998678704446263309",
        "998678683592171602",
        "998678699715067986",
    ],
    "enabled": True,
}


def test_guild_onboarding_serialization():
    d = GuildOnboarding._from_payload(GUILD_ONBOARDING)
    assert isinstance(d.prompts, tuple)
    for prompt in d.prompts:
        assert isinstance(prompt.options, tuple)
        for option in prompt.options:
            assert isinstance(option, PromptOption)
            assert isinstance(option.emoji, Emoji)

    assert d._to_payload() == GUILD_ONBOARDING
