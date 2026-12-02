import enum
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import ClassVar

from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.snowflake import Snowflake


class Kind(enum.IntEnum):
    A = 1


@dataclass(frozen=True, slots=True)
class Inner(Model):
    name: str


@dataclass(frozen=True, slots=True)
class Thing(Model):
    id: Snowflake
    kind: Kind
    when: datetime | None = None
    inner: Inner | None = None
    note: str | MISSING = MISSING

    _transforms: ClassVar = {
        "id": Snowflake,
        "kind": Kind,
        "when": datetime.fromisoformat,
        "inner": Inner,
    }


def test_from_payload_transforms_and_fills_missing():
    thingy = Thing._from_payload(
        {
            "id": "1234567890",
            "kind": 1,
            "when": "2026-01-02T03:04:05+00:00",
            "inner": {"name": "zcord"},
        }
    )
    assert isinstance(thingy.id, Snowflake)
    assert thingy.id == 1234567890
    assert thingy.kind is Kind.A
    assert thingy.when == datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)
    assert thingy.inner is not None and thingy.inner.name == "zcord"
    assert thingy.note is MISSING


def test_to_payload_drops_missing_and_dumps_values():
    thingy = Thing._from_payload({"id": "1", "kind": 1})
    payload = thingy._to_payload()
    assert payload == {"id": "1", "kind": 1, "when": None, "inner": None}


def test_merge_prefers_other_then_fills_from_self():
    base = Thing._from_payload({"id": "1", "kind": 1, "note": "old"})
    patch = Thing._from_payload({"id": "1", "note": "new"})
    merged = base._merge(patch)
    assert merged.note == "new"
    assert merged.kind is Kind.A


def test_snowflake_created_at_decodes_timestamp():
    assert Snowflake(1234567890).created_at == datetime(
        2015, 1, 1, 0, 0, 0, 294000, tzinfo=UTC
    )
