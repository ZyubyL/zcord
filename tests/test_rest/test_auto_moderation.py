import pytest

from zcord.enums import ActionType, EventType, TriggerType
from zcord.http.rest import (
    create_auto_moderation_rule,
    delete_auto_moderation_rule,
    get_auto_moderation_rule,
    list_auto_moderation_rules_for_guid,
    modify_auto_moderation_rule,
)
from zcord.models.auto_moderation import (
    ActionMetadata,
    AutoModerationAction,
    TriggerMetadata,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

RULE_PAYLOAD = {
    "id": "969707018069872670",
    "guild_id": "613425648685547541",
    "name": "Keyword Filter 1",
    "creator_id": "423457898095789043",
    "trigger_type": 1,
    "event_type": 1,
    "actions": [
        {
            "type": 1,
            "metadata": {
                "custom_message": (
                    "Please keep financial discussions "
                    "limited to the #finance channel"
                )
            },
        },
        {"type": 2, "metadata": {"channel_id": "123456789123456789"}},
        {"type": 3, "metadata": {"duration_seconds": 60}},
    ],
    "trigger_metadata": {
        "keyword_filter": ["cat*", "*dog", "*ana*", "i like c++"],
        "regex_patterns": ["(b|c)at", "^(?:[0-9]{1,3}\\.){3}[0-9]{1,3}$"],
    },
    "enabled": True,
    "exempt_roles": ["323456789123456789", "423456789123456789"],
    "exempt_channels": ["523456789123456789"],
}


async def test_list_auto_moderation_rules_for_guid() -> None:
    transport = MockTransport([RULE_PAYLOAD])

    rules = await list_auto_moderation_rules_for_guid(
        transport,  # ty: ignore[invalid-argument-type]
        613425648685547541,
    )

    assert transport.last == (
        "GET",
        "/guilds/613425648685547541/auto-moderation/rules",
        {},
    )
    assert len(rules) == 1
    assert rules[0].id == Snowflake(969707018069872670)


async def test_get_auto_moderation_rule() -> None:
    transport = MockTransport(RULE_PAYLOAD)

    rule = await get_auto_moderation_rule(
        transport,  # ty: ignore[invalid-argument-type]
        613425648685547541,
        969707018069872670,
    )

    assert transport.last == (
        "GET",
        "/guilds/613425648685547541/auto-moderation/rules/969707018069872670",
        {},
    )
    assert rule.name == "Keyword Filter 1"
    assert rule.trigger_type == TriggerType.KEYWORD


async def test_create_auto_moderation_rule() -> None:
    transport = MockTransport(RULE_PAYLOAD)

    rule = await create_auto_moderation_rule(
        transport,  # ty: ignore[invalid-argument-type]
        613425648685547541,
        name="Keyword Filter 1",
        event_type=EventType.MESSAGE_SEND,
        trigger_type=TriggerType.KEYWORD,
        trigger_metadata=TriggerMetadata(
            keyword_filter=("cat*", "*dog"),
        ),
        actions=[
            AutoModerationAction(
                type=ActionType.BLOCK_MESSAGE,
                metadata=ActionMetadata(custom_message="Nope"),
            )
        ],
        enabled=True,
        reason="setup rule",
    )

    assert transport.last == (
        "POST",
        "/guilds/613425648685547541/auto-moderation/rules",
        {
            "json": {
                "name": "Keyword Filter 1",
                "event_type": 1,
                "trigger_type": 1,
                "trigger_metadata": {"keyword_filter": ["cat*", "*dog"]},
                "actions": [
                    {
                        "type": 1,
                        "metadata": {"custom_message": "Nope"},
                    }
                ],
                "enabled": True,
            },
            "reason": "setup rule",
        },
    )
    assert rule.id == Snowflake(969707018069872670)


async def test_modify_auto_moderation_rule() -> None:
    transport = MockTransport(RULE_PAYLOAD)

    rule = await modify_auto_moderation_rule(
        transport,  # ty: ignore[invalid-argument-type]
        613425648685547541,
        969707018069872670,
        name="Keyword Filter 2",
        enabled=False,
        reason="disable rule",
    )

    assert transport.last == (
        "PATCH",
        "/guilds/613425648685547541/auto-moderation/rules/969707018069872670",
        {
            "json": {"name": "Keyword Filter 2", "enabled": False},
            "reason": "disable rule",
        },
    )
    assert rule.guild_id == Snowflake(613425648685547541)


async def test_delete_auto_moderation_rule() -> None:
    transport = MockTransport(None)

    await delete_auto_moderation_rule(
        transport,  # ty: ignore[invalid-argument-type]
        613425648685547541,
        969707018069872670,
        reason="cleanup",
    )

    assert transport.last == (
        "DELETE",
        "/guilds/613425648685547541/auto-moderation/rules/969707018069872670",
        {"reason": "cleanup"},
    )


async def test_auto_moderation_rule_validates_exempt_limits() -> None:
    transport = MockTransport(RULE_PAYLOAD)

    with pytest.raises(ValueError, match="exempt_roles"):
        await create_auto_moderation_rule(
            transport,  # ty: ignore[invalid-argument-type]
            613425648685547541,
            name="x",
            event_type=EventType.MESSAGE_SEND,
            trigger_type=TriggerType.KEYWORD,
            actions=[],
            exempt_roles=list(range(20)),
        )

    with pytest.raises(ValueError, match="exempt_channels"):
        await modify_auto_moderation_rule(
            transport,  # ty: ignore[invalid-argument-type]
            613425648685547541,
            969707018069872670,
            exempt_channels=list(range(50)),
        )

    assert transport.calls == []
