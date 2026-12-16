from zcord.models import Sku

SKU = {
    "id": "1088510058284990888",
    "type": 5,
    "dependent_sku_id": None,
    "application_id": "788708323867885999",
    "manifest_labels": None,
    "access_type": 1,
    "name": "Test Premium",
    "features": [],
    "release_date": None,
    "premium": False,
    "slug": "test-premium",
    "flags": 128,
    "show_age_gate": False,
}


def test_sku_serialization():
    d = Sku._from_payload(SKU)

    assert d._to_payload() == SKU
