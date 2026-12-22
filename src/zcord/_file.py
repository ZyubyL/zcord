from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class File:
    """A file to upload in a multipart/form-data request."""

    data: bytes
    """Raw file bytes."""

    filename: str
    """Name sent to Discord for this file."""

    content_type: str = "application/octet-stream"
    """Media type for the file part."""

    @classmethod
    def from_file(
        cls,
        file_path: str | Path,
        *,
        content_type: str = "application/octet-stream",
    ) -> File:
        """Read a file from disk.

        Args:
            file_path:
                Path to the file to read.
            content_type:
                Media type for the file part.

        Raises:
            ValueError:
                If `file_path` is not a file.
        """
        file_path = Path(file_path)
        if not file_path.is_file():
            raise ValueError(f"{file_path!r} is not a file.")
        return cls(
            file_path.read_bytes(),
            file_path.name,
            content_type=content_type,
        )
