from collections.abc import Iterable, MutableSequence
from typing import Any


class Route(MutableSequence[str]):
    def __init__(self, stops: Iterable[str] = ()) -> None:
        self.stops: list[str] = []
        self.extend(stops)

    def __len__(self) -> int:
        return len(self.stops)

    def __getitem__(self, index: Any) -> Any:
        return self.stops[index]

    def __setitem__(self, index: Any, value: Any) -> None:
        if not value.strip():
            raise ValueError
        self.stops[index] = value.strip()

    def __delitem__(self, index: Any) -> None:
        self.stops.pop(index)

    def insert(self, index: int, value: str) -> None:
        if not value.strip():
            raise ValueError
        self.stops.insert(index, value.strip())

    def __repr__(self) -> str:
        return f"Route({self.stops!r})"
