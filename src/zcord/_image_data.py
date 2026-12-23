"""https://docs.discord.com/developers/reference#image-data"""

import base64
from pathlib import Path


class ImageData:
    """Represent an image."""

    def __init__(self, ext: str, b64: str):
        """
        Args:
            ext:
                Image extension. Supports jpg, jpeg, png, gif, webp, and avif.
            b64:
                Base64 encoded data of the image.

        Raises:
            ValueError:
                invalid file extension.
        """
        ext = ext.lower().lstrip(".")
        if ext == "jpg":
            ext = "jpeg"
        if ext not in {"jpeg", "png", "gif", "webp", "avif"}:
            raise ValueError(
                "expect file extension to be one of jpg, jpeg, png, gif, webp, "
                f"avif, got {ext!r}"
            )
        self.ext = ext
        self.b64 = b64

    @classmethod
    def from_file(
        cls,
        file_path: str | Path,
        ext: str | None = None,
    ) -> ImageData:
        """Convert the file into an ImageData.

        Args:
            file_path:
                Path to the image file.
            ext:
                Extension of the image file.
        """
        file_path = Path(file_path)
        if not file_path.is_file():
            raise ValueError(f"{file_path!r} is not a file.")
        if ext is None:
            ext = file_path.suffix
        return cls(
            ext=ext,
            b64=base64.b64encode(file_path.read_bytes()).decode("ascii"),
        )

    def to_string(self) -> str:
        return f"data:image/{self.ext};base64,{self.b64}"
