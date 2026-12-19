"""https://docs.discord.com/developers/reference#image-data"""

import base64
from pathlib import Path
from typing import Literal


class ImageData:
    """Represent an image."""

    def __init__(self, ext: Literal["jpeg", "png", "gif"], b64: str):
        """
        Args:
            ext:
                The image extension
            b64:
                Base64 encoded data of the image.
        """
        self.ext = ext
        self.b64 = b64

    @classmethod
    def from_file(
        cls,
        file_path: str | Path,
        ext: Literal["jpeg", "png", "gif"] | None = None,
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
            extension = file_path.suffix.lower().lstrip(".")
            if extension == "jpg":
                extension = "jpeg"
            if extension not in ("jpeg", "png", "gif"):
                raise ValueError(
                    "expect file extension is one of jpg, jpeg, png, gif, "
                    f"got {extension!r}"
                )
            ext = extension
        return cls(
            ext=ext,
            b64=base64.b64encode(file_path.read_bytes()).decode("ascii"),
        )

    def to_string(self) -> str:
        return f"data:image/{self.ext};base64,{self.b64}"
