import json
from typing import Any

JSONDecodeError = json.JSONDecodeError

try:
    import jiter

    def loads(data: bytes) -> Any:
        try:
            return jiter.from_json(data)
        except ValueError as err:
            raise JSONDecodeError(str(err), "", 0) from err

    def dumps(value: Any) -> bytes:
        return jiter.to_json(value)

except ModuleNotFoundError:

    def loads(data: bytes) -> Any:
        return json.loads(data)

    def dumps(value: Any) -> bytes:
        return json.dumps(value, separators=(",", ":")).encode()
