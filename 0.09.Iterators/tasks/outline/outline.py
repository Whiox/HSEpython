from collections.abc import Iterable, Iterator
from typing import Any

# Пункт плана: либо строка, либо вложенный список пунктов.
Item = str | list["Item"]


def flat(outline: Iterable[Item]) -> Iterator[str]:
    for line in outline:
        if isinstance(line, str):
            yield line
        if isinstance(line, list):
            yield from flat(line)


def numbered(outline: Iterable[Item], level: int = 0) -> Iterator[tuple[int, str]]:
    for line in outline:
        if isinstance(line, str):
            yield (level, line)
        if isinstance(line, list):
            yield from numbered(line, level + 1)


def depth(outline: Iterable[Item]) -> int:
    return max((depth(line) + 1 if isinstance(line, list) else 1 for line in outline), default=0)


def chain(*sources: Iterable[Any]) -> Iterator[Any]:
    for source in sources:
        yield from source
