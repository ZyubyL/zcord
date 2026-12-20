from typing import Any


class MockTransport:
    def __init__(self, body: Any = None) -> None:
        self.body = body
        self.calls: list[tuple[str, str, dict[str, Any]]] = []

    async def request(self, method: str, path: str, **kwargs: Any) -> Any:
        self.calls.append((method, path, kwargs))
        return self.body

    @property
    def last(self) -> tuple[str, str, dict[str, Any]]:
        assert self.calls, "no request was made"
        return self.calls[-1]
