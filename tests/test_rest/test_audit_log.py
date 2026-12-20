import pytest

from zcord.enums import AuditLogEvent
from zcord.http.rest import get_guild_audit_log
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

AUDIT_LOG_PAYLOAD = {
    "audit_log_entries": [
        {
            "target_id": "80351110224678912",
            "changes": [
                {
                    "key": "nick",
                    "old_value": "Nelly",
                    "new_value": "Nelly the Dog",
                }
            ],
            "user_id": "123456789012345678",
            "id": "175693764231233536",
            "action_type": 24,
            "reason": "Updated nickname",
        }
    ],
    "auto_moderation_rules": [],
    "guild_scheduled_events": [],
    "integrations": [],
    "threads": [],
    "users": [],
    "webhooks": [],
}


async def test_get_guild_audit_log() -> None:
    transport = MockTransport(AUDIT_LOG_PAYLOAD)

    log = await get_guild_audit_log(
        transport,  # ty: ignore[invalid-argument-type]
        290926798626357260,
        user_id=123456789012345678,
        action_type=AuditLogEvent.MEMBER_UPDATE,
        limit=10,
    )

    assert transport.last == (
        "GET",
        "/guilds/290926798626357260/audit-logs",
        {
            "params": {
                "user_id": 123456789012345678,
                "action_type": 24,
                "limit": 10,
            }
        },
    )
    assert len(log.audit_log_entries) == 1
    entry = log.audit_log_entries[0]
    assert entry.id == Snowflake(175693764231233536)
    assert entry.action_type == AuditLogEvent.MEMBER_UPDATE
    assert entry.user_id == 123456789012345678
    assert entry.reason == "Updated nickname"
    assert entry.changes is not None


async def test_get_guild_audit_log_validates_params() -> None:
    transport = MockTransport(AUDIT_LOG_PAYLOAD)

    with pytest.raises(ValueError, match="'before' must be older than 'after'"):
        await get_guild_audit_log(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            before=10,
            after=20,
        )

    with pytest.raises(ValueError, match="'limit' must be between 1 and 100"):
        await get_guild_audit_log(
            transport,  # ty: ignore[invalid-argument-type]
            1,
            limit=0,
        )

    assert transport.calls == []
