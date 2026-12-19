import base64
from pathlib import Path

import pytest

from zcord import ImageData
from zcord.models.base import _dump_value

ASSET = Path("docs/assets/zcord_original.png")


def test_image_data_from_file_png():
    image = ImageData.from_file(ASSET)

    assert image.ext == "png"
    data = image.to_string()
    assert data.startswith("data:image/png;base64,")
    assert base64.b64decode(data.split(",", 1)[1]) == ASSET.read_bytes()


def test_image_data_from_file_jpg_maps_to_jpeg(tmp_path: Path):
    path = tmp_path / "icon.jpg"
    path.write_bytes(b"fake")

    image = ImageData.from_file(path)

    assert image.ext == "jpeg"
    assert image.to_string() == "data:image/jpeg;base64,ZmFrZQ=="


def test_image_data_rejects_unknown_extension(tmp_path: Path):
    path = tmp_path / "icon.bmp"
    path.write_bytes(b"x")

    with pytest.raises(ValueError):
        ImageData.from_file(path)


def test_image_data_dump_value():
    image = ImageData("png", base64.b64encode(b"abc").decode("ascii"))

    assert _dump_value(image) == "data:image/png;base64,YWJj"
