from __future__ import annotations

from typing import TYPE_CHECKING

from zcord.api.gateway.models import GetGatewayBotResponse

from ._common import fetch_model

if TYPE_CHECKING:
    from zcord.http.client import HTTPClient


async def get_gateway_bot(http: HTTPClient) -> GetGatewayBotResponse:
    """Fetch gateway connection info for the current bot.

    Returns:
        Gateway URL, recommended shard count, and session start limits.
    """
    return await fetch_model(http, GetGatewayBotResponse, "GET", "/gateway/bot")
