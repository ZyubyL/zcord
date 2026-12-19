"""Discord REST API."""

from typing import TYPE_CHECKING, Any

from zcord import errors
from zcord.missing import MISSING
from zcord.models.application import Application
from zcord.models.application_identity_profile import (
    ApplicationIdentity,
    ApplicationIdentityProfile,
)
from zcord.models.application_role_connection_metadata import (
    ApplicationRoleConnectionMetadata,
)
from zcord.models.base import Model, _dump_value
from zcord.models.user import User

if TYPE_CHECKING:
    from zcord.http.transport import Body, Transport
    from zcord.models.application_identity_profile import ProfileData
    from zcord.snowflake import Snowflake

__all__ = (
    "delete_application_identity",
    "get_application_identities_by_external_id",
    "get_application_identities_by_user_id",
    "get_application_identity_profile",
    "get_application_role_connection_metadata_records",
    "get_current_bot_application_information",
    "get_current_user",
    "get_user",
    "update_application_identity_profile",
)


def _json(**fields) -> dict[str, Any] | MISSING:
    """Build a JSON object, skipping MISSING fields."""
    return {
        k: _dump_value(v) for k, v in fields.items() if v is not MISSING
    } or MISSING


async def _request(
    transport: Transport, method: str, path: str, **kwargs
) -> Body:
    return await transport.request(method, path, **kwargs)


async def _request_dict(
    transport: Transport, method: str, path: str, **kwargs
) -> dict[str, Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, dict):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _request_list(
    transport: Transport, method: str, path: str, **kwargs
) -> list[Any]:
    body = await transport.request(method, path, **kwargs)
    if not isinstance(body, list):
        raise errors.HTTPError(status=200, method=method, path=path, body=body)
    return body


async def _model[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> T:
    return model._from_payload(
        await _request_dict(transport, method, path, **kwargs)
    )


async def _models[T: Model](
    transport: Transport, model: type[T], method: str, path: str, **kwargs
) -> list[T]:
    return [
        model._from_payload(item)
        for item in await _request_list(transport, method, path, **kwargs)
    ]


async def get_current_bot_application_information(
    transport: Transport,
) -> Application:
    """Get the bot's application object.

    https://docs.discord.com/developers/topics/oauth2#get-current-bot-application-information
    """
    return await _model(
        transport, Application, "GET", "/oauth2/applications/@me"
    )


async def get_current_user(transport: Transport) -> User:
    """Get the user object of the requester's account."""
    return await _model(transport, User, "GET", "/users/@me")


async def get_user(transport: Transport, user_id: int | Snowflake) -> User:
    """Get a user object for a given user ID."""
    return await _model(transport, User, "GET", f"/users/{user_id}")


async def update_application_identity_profile(
    transport: Transport,
    application_id: int | Snowflake,
    user_id: int | Snowflake,
    provider_issued_user_id: str,
    *,
    username: str | MISSING = MISSING,
    data: ProfileData | MISSING = MISSING,
) -> None:
    """Update a user's application identity profile.

    https://docs.discord.com/developers/resources/application-identity-profile#update-application-identity-profile

    Args:
        application_id:
            The ID of your application.
        user_id:
            The Discord user ID.
        provider_issued_user_id:
            The user's ID in your system.
        username:
            The user's username in your system.
        data:
            The profile data to update.

            Notes:
                The `data` field is fully replaced on every `PATCH`. \
                If you include data in your request body, the entire previous \
                data payload is overwritten and any fields you omit are lost. \
                Always send the complete set of data you want stored. \
                If you omit data from the request body entirely, \
                existing data is left untouched.
    """
    await _request(
        transport,
        "PATCH",
        f"/applications/{application_id}/users/{user_id}/identities/{provider_issued_user_id}/profile",
        json=_json(username=username, data=data),
    )


async def get_application_identity_profile(
    transport: Transport,
    application_id: int | Snowflake,
    user_id: int | Snowflake,
    provider_issued_user_id: str,
) -> ApplicationIdentityProfile:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identity-profile

    Args:
        application_id:
            The ID of your application.
        user_id:
            The Discord user ID
        provider_issued_user_id:
            The user's ID in your system.
    """
    return await _model(
        transport,
        ApplicationIdentityProfile,
        "GET",
        f"/applications/{application_id}/users/{user_id}/identities/{provider_issued_user_id}/profile",
    )


async def get_application_identities_by_user_id(
    transport: Transport,
    user_id: int | Snowflake,
    application_id: int | Snowflake,
) -> list[ApplicationIdentity]:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identities-by-user-id

    Args:
        user_id:
            The Discord user ID.
        application_id:
            The ID of your application.
    """
    body = await _request_dict(
        transport,
        "GET",
        f"/users/{user_id}/application-identities/{application_id}",
    )
    return [
        ApplicationIdentity._from_payload(item) for item in body["identities"]
    ]


async def get_application_identities_by_external_id(
    transport: Transport,
    application_id: int | Snowflake,
    provider_type: str,
    provider_issued_user_id: str,
    *,
    provider_id: str | MISSING = MISSING,
) -> list[ApplicationIdentity]:
    """https://docs.discord.com/developers/resources/application-identity-profile#get-application-identities-by-external-id

    Args:
        application_id:
            The ID of your application.
        provider_type:
            The external account provider type.
        provider_issued_user_id:
            The user's ID in the external system.
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID.
    """
    body = await _request_dict(
        transport,
        "GET",
        f"/applications/{application_id}/application-identities/{provider_type}/{provider_issued_user_id}",
        params=_json(provider_id=provider_id),
    )
    return [
        ApplicationIdentity._from_payload(item) for item in body["identities"]
    ]


async def delete_application_identity(
    transport: Transport,
    user_id: int | Snowflake,
    application_id: int | Snowflake,
    provider_type: str,
    provider_issued_user_id: str,
    *,
    provider_id: str | MISSING = MISSING,
) -> None:
    """https://docs.discord.com/developers/resources/application-identity-profile#delete-application-identity

    Args:
        user_id:
            The Discord user ID.
        application_id:
            The ID of your application.
        provider_type:
            The external account provider type.
        provider_issued_user_id:
            The user's ID in the external system.
        provider_id:
            Provider-specific identifier used to disambiguate \
            matching provider type and provider-issued user ID.
    """
    await _request(
        transport,
        "POST",
        f"/users/{user_id}/application-identities/{application_id}/{provider_type}/{provider_issued_user_id}/delete",
        json=_json(provider_id=provider_id),
    )


async def get_application_role_connection_metadata_records(
    transport: Transport,
    application_id: int | Snowflake,
) -> list[ApplicationRoleConnectionMetadata]:
    """https://docs.discord.com/developers/resources/application-role-connection-metadata#get-application-role-connection-metadata-records"""
    return await _models(
        transport,
        ApplicationRoleConnectionMetadata,
        "GET",
        f"/applications/{application_id}/role-connections/metadata",
    )


# async def update_application_role_connection_metadata_records(
#     transport: Transport,
#     application_id: int | Snowflake,
# ) -> list[ApplicationRoleConnectionMetadata]:
#     """https://docs.discord.com/developers/resources/application-role-connection-metadata#update-application-role-connection-metadata-records"""
#     return await _models(
#         transport,
#         ApplicationRoleConnectionMetadata,
#         "PUT",
#         f"/applications/{application_id}/role-connections/metadata",
#     )
