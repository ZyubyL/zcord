from __future__ import annotations

from typing import TYPE_CHECKING, SupportsInt

from zcord.api.auto_moderation.models import (
    AutoModerationRule,
    CreateAutoModerationRule,
    ModifyAutoModerationRule,
)

from ._common import fetch_model, fetch_models, snowflake

if TYPE_CHECKING:
    from zcord.http.client import HTTPClient


async def list_auto_moderation_rules_for_guild(
    http: HTTPClient,
    *,
    guild_id: SupportsInt,
) -> list[AutoModerationRule]:
    """Get a list of all rules currently configured for the guild.

    Requires [`MANAGE_GUILD`][zcord.bitfields.Permission.MANAGE_GUILD] \
    permission.

    Returns:
        A list of auto moderation rule for the given guild.
    """
    return await fetch_models(
        http,
        AutoModerationRule,
        "GET",
        f"/guilds/{snowflake(guild_id)}/auto-moderation/rules",
    )


async def get_auto_moderation_rule(
    http: HTTPClient,
    *,
    guild_id: SupportsInt,
    auto_moderation_rule_id: SupportsInt,
) -> AutoModerationRule:
    """Get a single auto moderation rule in the guild by its ID.

    Requires [`MANAGE_GUILD`][zcord.bitfields.Permission.MANAGE_GUILD] \
    permission.

    Returns:
        The auto moderation rule
    """
    return await fetch_model(
        http,
        AutoModerationRule,
        "GET",
        f"/guilds/{snowflake(guild_id)}/auto-moderation"
        f"/rules/{snowflake(auto_moderation_rule_id)}",
    )


async def create_auto_moderation_rule(
    http: HTTPClient, *, guild_id: SupportsInt, rule: CreateAutoModerationRule
) -> AutoModerationRule:
    """Create a new auto moderation rule.

    Requires [`MANAGE_GUILD`][zcord.bitfields.Permission.MANAGE_GUILD] \
    permission.

    Returns:
        The newly created rule.
    """
    json = rule._to_payload()
    reason = json.pop("reason", None)
    return await fetch_model(
        http,
        AutoModerationRule,
        "POST",
        f"/guilds/{snowflake(guild_id)}/auto-moderation/rules",
        json=json,
        reason=reason,
    )


async def modify_auto_moderation_rule(
    http: HTTPClient,
    *,
    guild_id: SupportsInt,
    rule_id: SupportsInt,
    updated: ModifyAutoModerationRule,
) -> AutoModerationRule:
    """Modify an auto moderation rule.

    Requires [`MANAGE_GUILD`][zcord.bitfields.Permission.MANAGE_GUILD] \
    permission.

    Returns:
        The updated rule.
    """
    json = updated._to_payload()
    reason = json.pop("reason", None)
    return await fetch_model(
        http,
        AutoModerationRule,
        "PATCH",
        f"/guilds/{snowflake(guild_id)}/auto-moderation"
        f"/rules/{snowflake(rule_id)}",
        json=json,
        reason=reason,
    )


async def delete_auto_moderation_rule(
    http: HTTPClient,
    *,
    guild_id: SupportsInt,
    rule_id: SupportsInt,
    reason: str | None = None,
) -> bool:
    """Delete an auto moderation rule.

    Requires [`MANAGE_GUILD`][zcord.bitfields.Permission.MANAGE_GUILD] \
    permission.

    Returns:
        Whether the action was performed successfully or not.
    """
    resp = await http.request(
        "DELETE",
        f"/guilds/{snowflake(guild_id)}/auto-moderation"
        f"/rules/{snowflake(rule_id)}",
        reason=reason,
    )
    return resp is None
