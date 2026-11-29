from __future__ import annotations

from typing import TYPE_CHECKING, SupportsInt

from zcord.api.application.models import (
    ActivityInstance,
    Application,
    EditCurrentApplication,
)

from ._common import fetch_model, snowflake

if TYPE_CHECKING:
    from zcord.http.client import HTTPClient


async def get_current_application(http: HTTPClient) -> Application:
    """
    Returns:
        The application associated with the requesting bot user.
    """
    return await fetch_model(http, Application, "GET", "/applications/@me")


async def edit_current_application(
    http: HTTPClient,
    *,
    edit: EditCurrentApplication,
) -> Application:
    """Edit properties of the app associated with the requesting bot user. \
    Only properties that are passed will be updated.

    Returns:
        The updated application object on success.
    """
    return await fetch_model(
        http,
        Application,
        "PATCH",
        "/applications/@me",
        json=edit._to_payload(),
    )


async def get_application_activity_instance(
    http: HTTPClient,
    *,
    application_id: SupportsInt,
    instance_id: str,
) -> ActivityInstance:
    """
    Returns:
        A serialized activity instance, if it exists. \
        Useful for preventing unwanted activity sessions.
    """
    return await fetch_model(
        http,
        ActivityInstance,
        "GET",
        f"/applications/{snowflake(application_id)}/activity-instances/{instance_id}",
    )
