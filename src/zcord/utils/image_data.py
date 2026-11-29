from __future__ import annotations

import base64
import mimetypes
from pathlib import Path
from typing import Self

_SUPPORTED_MEDIA_TYPES = frozenset({"image/jpeg", "image/png", "image/gif"})


class ImageData(str):
    """A Discord image data URI.

    Discord image fields accept data URIs in the form of
    `data:<media-type>;base64,<base64-data>`.
    """

    @classmethod
    def from_bytes(cls, data: bytes, *, media_type: str) -> Self:
        """Build image data from raw bytes.

        Args:
            data:
                Raw image bytes.
            media_type:
                Image media type, for example `image/png`.
        """
        if media_type not in _SUPPORTED_MEDIA_TYPES:
            raise ValueError(
                f"Unsupported media type {media_type!r}; "
                f"expected one of {', '.join(sorted(_SUPPORTED_MEDIA_TYPES))}"
            )
        encoded = base64.b64encode(data).decode("ascii")
        return cls(f"data:{media_type};base64,{encoded}")

    # TODO: Might want to support async for this
    @classmethod
    def from_file(
        cls, path: str | Path, *, media_type: str | None = None
    ) -> Self:
        """Build image data from a local file.

        Args:
            path:
                Path to the image file.
            media_type:
                Optional explicit media type.
        """
        file_path = Path(path)
        data = file_path.read_bytes()

        if media_type is None:
            guessed, _ = mimetypes.guess_type(file_path.name)
            media_type = guessed

        if media_type is None:
            raise ValueError(
                f"Could not guess media type for {file_path.name!r}"
            )
        return cls.from_bytes(data, media_type=media_type)
