from compression import zstd


class ZstdStream:
    """zstd-stream handler for the Discord gateway."""

    def __init__(self) -> None:
        self._decompressor = zstd.ZstdDecompressor()

    def feed(self, chunk: bytes) -> list[bytes]:
        out = self._decompressor.decompress(chunk)

        while not self._decompressor.needs_input and not self._decompressor.eof:
            more = self._decompressor.decompress(b"")
            if not more:
                break
            out += more
        return [out] if out else []

    def reset(self) -> None:
        self._decompressor = zstd.ZstdDecompressor()
