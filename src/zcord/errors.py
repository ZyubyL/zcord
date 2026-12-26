from typing import Any


class ZcordError(Exception):
    """Base exception for all zcord errors."""


class HTTPError(ZcordError):
    """An HTTP request to Discord failed."""

    def __init__(
        self,
        *,
        status: int,
        method: str,
        path: str,
        body: dict[str, Any] | list[Any] | str | None,
    ) -> None:
        self.status = status
        self.method = method
        self.path = path
        self.body = body

        self.code: int | None = None
        self.text: str | None = None
        self.errors: Any = None

        if isinstance(body, dict):
            code = body.get("code")
            message = body.get("message")
            self.code = code if isinstance(code, int) else None
            self.text = message if isinstance(message, str) else None
            self.errors = body.get("errors")

        if self.text is None:
            self.text = body if isinstance(body, str) else str(body)

        super().__init__(
            f"{method} {path} failed with {status}"
            + (f" ({self.code})" if self.code is not None else "")
            + f": {self.text}"
        )


class GatewayReconnectError(ZcordError):
    """Gateway asked to reconnect."""

    def __init__(self, *, resumable: bool = True) -> None:
        self.resumable = resumable
