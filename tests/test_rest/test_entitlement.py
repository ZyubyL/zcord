import pytest

from zcord.enums import EntitlementOwnerType
from zcord.http.rest import (
    consume_an_entitlement,
    create_test_entitlement,
    delete_test_entitlement,
    get_entitlement,
    list_entitlements,
)
from zcord.snowflake import Snowflake

from .mock_transport import MockTransport

ENTITLEMENT_PAYLOAD = {
    "id": "1019653849998299136",
    "sku_id": "1019475255913222144",
    "application_id": "1019370614521200640",
    "user_id": "771129655544643584",
    "promotion_id": None,
    "type": 8,
    "deleted": False,
    "gift_code_flags": 0,
    "consumed": False,
    "starts_at": "2022-09-14T17:00:18.704163+00:00",
    "ends_at": "2022-10-14T17:00:18.704163+00:00",
    "guild_id": "1015034326372454400",
    "subscription_id": "1019653835926409216",
}


async def test_list_entitlements() -> None:
    transport = MockTransport([ENTITLEMENT_PAYLOAD])

    entitlements = await list_entitlements(
        transport,  # ty: ignore[invalid-argument-type]
        3,
        user_id=4,
        sku_ids=[2, 8],
        before=9,
        after=1,
        limit=50,
        guild_id=5,
        exclude_ended=True,
        exclude_deleted=False,
    )

    assert transport.last == (
        "GET",
        "/applications/3/entitlements",
        {
            "params": {
                "user_id": 4,
                "sku_ids": "2,8",
                "before": 9,
                "after": 1,
                "limit": 50,
                "guild_id": 5,
                "exclude_ended": True,
                "exclude_deleted": False,
            }
        },
    )
    assert len(entitlements) == 1
    assert entitlements[0].id == Snowflake(1019653849998299136)
    assert entitlements[0].sku_id == Snowflake(1019475255913222144)


async def test_list_entitlements_limit_validation() -> None:
    transport = MockTransport([])

    with pytest.raises(ValueError, match="limit"):
        await list_entitlements(
            transport,  # ty: ignore[invalid-argument-type]
            3,
            limit=0,
        )


async def test_get_entitlement() -> None:
    transport = MockTransport(ENTITLEMENT_PAYLOAD)

    entitlement = await get_entitlement(
        transport,  # ty: ignore[invalid-argument-type]
        1019370614521200640,
        1019653849998299136,
    )

    assert transport.last == (
        "GET",
        "/applications/1019370614521200640/entitlements/1019653849998299136",
        {},
    )
    assert entitlement.id == Snowflake(1019653849998299136)


async def test_consume_an_entitlement() -> None:
    transport = MockTransport(None)

    await consume_an_entitlement(
        transport,  # ty: ignore[invalid-argument-type]
        1019370614521200640,
        1019653849998299136,
    )

    assert transport.last == (
        "POST",
        "/applications/1019370614521200640/entitlements/1019653849998299136/consume",
        {},
    )


async def test_create_test_entitlement() -> None:
    transport = MockTransport(ENTITLEMENT_PAYLOAD)

    entitlement = await create_test_entitlement(
        transport,  # ty: ignore[invalid-argument-type]
        1019370614521200640,
        sku_id="999184799365857331",
        owner_id="847184799365857999",
        owner_type=EntitlementOwnerType.GUILD,
    )

    assert transport.last == (
        "POST",
        "/applications/1019370614521200640/entitlements",
        {
            "json": {
                "sku_id": "999184799365857331",
                "owner_id": "847184799365857999",
                "owner_type": 1,
            }
        },
    )
    assert entitlement.application_id == Snowflake(1019370614521200640)


async def test_delete_test_entitlement() -> None:
    transport = MockTransport(None)

    await delete_test_entitlement(
        transport,  # ty: ignore[invalid-argument-type]
        1019370614521200640,
        1019653849998299136,
    )

    assert transport.last == (
        "DELETE",
        "/applications/1019370614521200640/entitlements/1019653849998299136",
        {},
    )
