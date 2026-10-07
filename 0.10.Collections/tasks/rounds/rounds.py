from collections.abc import Iterable, Sequence
from itertools import count, cycle, islice


def duty(people: Sequence[str], weeks: int) -> list[str]:
    if weeks < 0:
        raise ValueError
    return list(islice(cycle(people), weeks))


def numbered(items: Iterable[str], start: int = 1, step: int = 1) -> list[tuple[int, str]]:
    return list(zip(count(start=start, step=step), items))


def padded(items: Iterable[str], size: int, filler: str) -> list[str]:
    return list(islice(items, 0, size)) + [filler] * (max(0, size - len(list(items))))


def page(items: Iterable[str], number: int, size: int) -> list[str]:
    if number < 1 or size < 1:
        raise ValueError
    return list(islice(items, (number - 1) * size, (number - 1) * size + size))
