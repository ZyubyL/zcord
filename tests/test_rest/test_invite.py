import pytest

from zcord._file import File
from zcord.enums import GetTargetUsersJobStatusCode
from zcord.http.rest import (
    add_target_user,
    bulk_add_target_users,
    bulk_delete_target_users,
    delete_invite,
    get_invite,
    get_target_users,
    get_target_users_job_status,
    remove_target_user,
    update_target_users,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

_INVITE = {
    "type": 0,
    "code": "abc123",
    "channel": {
        "id": "10",
        "type": 0,
        "name": "general",
    },
    "expires_at": None,
    "flags": 0,
}


async def test_get_invite() -> None:
    transport = MockTransport(_INVITE)

    invite = await get_invite(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        with_counts=True,
        guild_scheduled_event_id=Snowflake(42),
    )

    assert transport.last == (
        "GET",
        "/invites/abc123",
        {
            "params": {
                "with_counts": True,
                "guild_scheduled_event_id": "42",
            }
        },
    )
    assert invite.code == "abc123"


async def test_delete_invite() -> None:
    transport = MockTransport(_INVITE)

    invite = await delete_invite(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        reason="expired",
    )

    assert transport.last == (
        "DELETE",
        "/invites/abc123",
        {"reason": "expired"},
    )
    assert invite.code == "abc123"


async def test_get_target_users() -> None:
    transport = MockTransport("user_id\n123\n456\n\n")

    users = await get_target_users(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
    )

    assert transport.last == (
        "GET",
        "/invites/abc123/target-users",
        {},
    )
    assert users == [Snowflake(123), Snowflake(456)]


async def test_add_target_user() -> None:
    transport = MockTransport(None)

    await add_target_user(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        123,
    )

    assert transport.last == (
        "PUT",
        "/invites/abc123/target-users/123",
        {},
    )


async def test_remove_target_user() -> None:
    transport = MockTransport(None)

    await remove_target_user(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        123,
    )

    assert transport.last == (
        "DELETE",
        "/invites/abc123/target-users/123",
        {},
    )


async def test_update_target_users_with_file() -> None:
    transport = MockTransport(None)
    file = File(b"user_id\n123", "users.csv", content_type="text/csv")

    await update_target_users(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        target_users_file=file,
    )

    assert transport.last == (
        "PUT",
        "/invites/abc123/target-users",
        {"files": {"target_users_file": file}},
    )


async def test_update_target_users_with_ids() -> None:
    transport = MockTransport(None)

    await update_target_users(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        target_user_ids=[123, Snowflake(456)],
    )

    method, path, kwargs = transport.last
    assert method == "PUT"
    assert path == "/invites/abc123/target-users"
    uploaded = kwargs["files"]["target_users_file"]
    assert uploaded.data == b"user_id\n123\n456"
    assert uploaded.filename == "target_users.csv"
    assert uploaded.content_type == "text/csv"


async def test_update_target_users_requires_exactly_one() -> None:
    transport = MockTransport(None)
    file = File(b"user_id\n123", "users.csv", content_type="text/csv")

    with pytest.raises(ValueError, match="exactly one"):
        await update_target_users(
            transport,  # ty: ignore[invalid-argument-type]
            "abc123",
        )

    with pytest.raises(ValueError, match="exactly one"):
        await update_target_users(
            transport,  # ty: ignore[invalid-argument-type]
            "abc123",
            target_users_file=file,
            target_user_ids=[123],
        )


async def test_bulk_add_target_users() -> None:
    transport = MockTransport(None)

    await bulk_add_target_users(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        user_ids=[123, Snowflake(456)],
    )

    assert transport.last == (
        "POST",
        "/invites/abc123/target-users/bulk-add",
        {"json": {"user_ids": [123, "456"]}},
    )


async def test_bulk_add_target_users_too_many() -> None:
    transport = MockTransport(None)

    with pytest.raises(ValueError, match="user_ids"):
        await bulk_add_target_users(
            transport,  # ty: ignore[invalid-argument-type]
            "abc123",
            user_ids=list(range(1001)),
        )


async def test_bulk_delete_target_users() -> None:
    transport = MockTransport(None)

    await bulk_delete_target_users(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
        user_ids=[123, Snowflake(456)],
    )

    assert transport.last == (
        "POST",
        "/invites/abc123/target-users/bulk-delete",
        {"json": {"user_ids": [123, "456"]}},
    )


async def test_bulk_delete_target_users_too_many() -> None:
    transport = MockTransport(None)

    with pytest.raises(ValueError, match="user_ids"):
        await bulk_delete_target_users(
            transport,  # ty: ignore[invalid-argument-type]
            "abc123",
            user_ids=list(range(1001)),
        )


async def test_get_target_users_job_status() -> None:
    transport = MockTransport(
        {
            "status": 3,
            "total_users": 100,
            "processed_users": 41,
            "created_at": "2025-01-08T12:00:00.000000+00:00",
            "completed_at": None,
            "error_message": "Failed to parse CSV file",
        }
    )

    job = await get_target_users_job_status(
        transport,  # ty: ignore[invalid-argument-type]
        "abc123",
    )

    assert transport.last == (
        "GET",
        "/invites/abc123/target-users/job-status",
        {},
    )
    assert job.status == GetTargetUsersJobStatusCode.FAILED
    assert job.total_users == 100
    assert job.processed_users == 41
    assert job.error_message == "Failed to parse CSV file"
