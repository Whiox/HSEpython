from collections.abc import Callable
from functools import partial
from typing import Any


def collect(source: Callable[[], Any], sentinel: Any) -> list[Any]:
    return list(iter(source, sentinel))


def read_chunks(read: Callable[[int], str], size: int) -> list[str]:
    if size <= 0:
        raise ValueError("Размер должен быть положительным")

    return list(iter(partial(read, size), ""))


def first_hit(source: Callable[[], Any], sentinel: Any, target: Any) -> int | None:
    for number, value in enumerate(iter(source, sentinel)):
        if value == target:
            return number + 1

    return None
