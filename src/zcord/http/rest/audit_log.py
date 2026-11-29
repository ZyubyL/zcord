from __future__ import annotations

from typing import TYPE_CHECKING, SupportsInt

from zcord.api.audit_log.models import AuditLog
from zcord.missing import MISSING

from ._common import clean_params, fetch_model, snowflake

if TYPE_CHECKING:
    from zcord import enums
    from zcord.http.client import HTTPClient


async def get_guild_audit_log(
    http: HTTPClient,
    *,
    guild_id: SupportsInt,
    user_id: SupportsInt | MISSING = MISSING,
    action_type: enums.AuditLogEvent | MISSING = MISSING,
    before: SupportsInt | MISSING = MISSING,
    after: SupportsInt | MISSING = MISSING,
    limit: int | MISSING = MISSING,
) -> AuditLog:
    """
    Args:
        user_id:
            Entries from a specific user ID
        action_type:
            Entries for a specific audit log event
        before:
            Entries with ID less than a specific audit log entry ID
        after:
            Entries with ID greater than a specific audit log entry ID
        limit:
            Maximum number of entries (1-100) to return, defaults to 50

    Returns:
        An audit log object for the guild. Requires the \
        [`VIEW_AUDIT_LOG`][zcord.bitfields.Permission.VIEW_AUDIT_LOG] \
        permission.

    Raises:
        ValueError:
            `limit` is not from 1-100 range.
    """
    if limit not in range(1, 101):
        raise ValueError("limit is not from 1-100 range.")

    return await fetch_model(
        http,
        AuditLog,
        "GET",
        f"/guilds/{snowflake(guild_id)}/audit-logs",
        params=clean_params(
            user_id=user_id, action_type=action_type, before=before, after=after
        ),
    )
