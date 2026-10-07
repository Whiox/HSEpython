from collections import OrderedDict
from typing import Any


class Recent:
    """Список недавних: помнит не больше `capacity` записей."""

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError
        self.capacity: int = capacity
        self.data: OrderedDict[str, Any] = OrderedDict()

    def put(self, key: str, value: Any) -> str | None:
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            old_key, _ = self.data.popitem(last=False)
            return old_key
        return None

    def get(self, key: str, default: Any = None) -> Any:
        if key not in self.data:
            return default
        self.data.move_to_end(key)
        return self.data[key]

    def forget(self, key: str) -> None:
        if key not in self.data:
            raise KeyError
        self.data.pop(key)

    def keys(self) -> list[str]:
        return list(self.data.keys())

    def __len__(self) -> int:
        return len(self.data)

    def __contains__(self, key: object) -> bool:
        return key in self.data

    def __repr__(self) -> str:
        return f"Recent({self.capacity}, {self.keys()!r})"
