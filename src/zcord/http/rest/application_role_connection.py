from __future__ import annotations

from typing import TYPE_CHECKING, SupportsInt

from zcord.api.application_role_connection_metadata.models import (
    ApplicationRoleConnectionMetadata,
)

from ._common import fetch_models, snowflake

if TYPE_CHECKING:
    from zcord.http.client import HTTPClient


async def get_application_role_connection_metadata_record(
    http: HTTPClient, *, application_id: SupportsInt
) -> list[ApplicationRoleConnectionMetadata]:
    """
    Returns:
        A list of application role connection metadata \
        for the given application.
    """
    return await fetch_models(
        http,
        ApplicationRoleConnectionMetadata,
        "GET",
        f"/applications/{snowflake(application_id)}/role-connections/metadata",
    )


async def update_application_role_connection_metadata_record(
    http: HTTPClient, *, application_id: SupportsInt
) -> list[ApplicationRoleConnectionMetadata]:
    """
    Returns:
        A list of updated application role connection metadata \
        for the given application.
    """
    return await fetch_models(
        http,
        ApplicationRoleConnectionMetadata,
        "PUT",
        f"/applications/{snowflake(application_id)}/role-connections/metadata",
    )
