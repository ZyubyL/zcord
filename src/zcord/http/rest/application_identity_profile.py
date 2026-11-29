from __future__ import annotations

from typing import TYPE_CHECKING, SupportsInt

from zcord.api.application_identity_profile.models import (
    ApplicationIdentity,
    ApplicationIdentityProfile,
    ProfileData,
)
from zcord.missing import MISSING

from ._common import clean_params, fetch_model, snowflake

if TYPE_CHECKING:
    from zcord.http.client import HTTPClient


async def update_application_identity_profile(
    http: HTTPClient,
    *,
    application_id: SupportsInt,
    user_id: SupportsInt,
    provider_issued_user_id: str,
    username: str | MISSING = MISSING,
    data: ProfileData | MISSING = MISSING,
) -> ApplicationIdentityProfile:
    """Updates the profile data on the user's \
    matching Application Identity record.

    Args:
        application_id:
            The ID of your application
        user_id:
            The Discord user ID
        provider_issued_user_id:
            The user's ID in your system
        username:
            The user's username in your system
        data:
            The profile data to update.

            Notes:
                This field is fully replaced on every `PATCH`.
                Omit it entirely to leave it unchanged.

    Returns:
        The updated Application Identity Profile object.

    Raises:
        ValueError:
            `username` is longer than 1024 characters.
    """
    if username is not MISSING and len(username) > 1024:
        raise ValueError("username cannot be longer than 1024 characters")

    return await fetch_model(
        http,
        ApplicationIdentityProfile,
        "PATCH",
        f"/applications/{snowflake(application_id)}"
        f"/users/{snowflake(user_id)}"
        f"/identities/{provider_issued_user_id}/profile",
        json=clean_params(username=username, data=data),
    )


async def get_application_identity_profile(
    http: HTTPClient,
    *,
    application_id: SupportsInt,
    user_id: SupportsInt,
    provider_issued_user_id: str,
) -> ApplicationIdentityProfile:
    """Get the Application Identity Profile stored \
    on the matching Application Identity for the specified user \
    and application.

    Args:
        application_id:
            The ID of your application
        user_id:
            The Discord user ID
        provider_issued_user_id:
            The user's ID in your system
    """
    return await fetch_model(
        http,
        ApplicationIdentityProfile,
        "GET",
        f"/applications/{snowflake(application_id)}"
        f"/users/{snowflake(user_id)}"
        f"/identities/{provider_issued_user_id}/profile",
    )


async def get_application_identities_by_user_id(
    http: HTTPClient,
    *,
    user_id: SupportsInt,
    application_id: SupportsInt,
) -> list[ApplicationIdentity]:
    """
    Args:
        user_id:
            The Discord user ID
        application_id:
            The ID of your application

    Returns:
        The application identities for the specified user and application.
    """
    resp = await http.request(
        "GET",
        f"/users/{snowflake(user_id)}/application-identities/{snowflake(application_id)}",
    )
    if not isinstance(resp, dict):
        raise
    return [
        ApplicationIdentity._from_payload(item) for item in resp["identities"]
    ]


async def get_application_identities_by_external_id(
    http: HTTPClient,
    *,
    application_id: SupportsInt,
    provider_type: str,
    provider_issued_user_id: str,
    provider_id: str | MISSING = MISSING,
) -> list[ApplicationIdentity]:
    """
    Args:
        application_id:
            The ID of your application
        provider_type:
            The external account provider type
        provider_issued_user_id:
            The user's ID in your system
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID

    Returns:
        The application identities for the user/application record \
        currently associated with the specified external ID.
    """
    resp = await http.request(
        "GET",
        f"/applications/{snowflake(application_id)}"
        f"/application-identities/{provider_type}/{provider_issued_user_id}",
        json=clean_params(provider_id=provider_id),
    )
    if not isinstance(resp, dict):
        raise
    return [
        ApplicationIdentity._from_payload(item) for item in resp["identities"]
    ]


async def delete_application_identity(
    http: HTTPClient,
    *,
    user_id: SupportsInt,
    application_id: SupportsInt,
    provider_type: str,
    provider_issued_user_id: str,
    provider_id: str | MISSING = MISSING,
) -> bool:
    """
    Deletes one Application Identity and its associated profile data \
    for the specified user and application.

    Args:
        user_id:
            The Discord user ID
        application_id:
            The ID of your application
        provider_type:
            The external account provider type
        provider_issued_user_id:
            The user's ID in your system
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID

    Returns:
        Whether the action was performed successfully or not.
    """
    resp = await http.request(
        "POST",
        f"/users/{snowflake(user_id)}/application-identities/{snowflake(application_id)}"
        f"/{provider_type}/{provider_issued_user_id}/delete",
        json=clean_params(provider_id=provider_id),
    )
    return resp is None
