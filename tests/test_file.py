
from typing import TYPE_CHECKING

import pytest

from zcord._file import File

if TYPE_CHECKING:
    from pathlib import Path


def test_from_file_reads_bytes_and_name(tmp_path: Path) -> None:
    path = tmp_path / "users.csv"
    path.write_bytes(b"id\n1\n")

    file = File.from_file(path, content_type="text/csv")

    assert file.data == b"id\n1\n"
    assert file.filename == "users.csv"
    assert file.content_type == "text/csv"


def test_from_file_rejects_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="is not a file"):
        File.from_file(tmp_path)
