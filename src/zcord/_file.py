from pathlib import Path


class File:
    """A file to upload in a multipart/form-data request."""

    def __init__(
        self,
        data: bytes,
        filename: str,
        *,
        content_type: str = "application/octet-stream",
    ) -> None:
        self.data = data
        self.filename = filename
        self.content_type = content_type

    @classmethod
    def from_file(
        cls,
        file_path: str | Path,
        *,
        content_type: str = "application/octet-stream",
    ) -> File:
        """Read a file from disk."""
        file_path = Path(file_path)
        if not file_path.is_file():
            raise ValueError(f"{file_path!r} is not a file.")
        return cls(
            file_path.read_bytes(), file_path.name, content_type=content_type
        )
