from collections.abc import Iterable, Iterator
from typing import Any

# Строка журнала: предмет и балл.
Row = tuple[str, int]


def only(rows: Iterable[Row], subject: str) -> Iterator[Row]:
    for row in rows:
        if row[0] == subject:
            yield row


def scores(rows: Iterable[Row]) -> Iterator[int]:
    return (row[1] for row in rows)


def passing(values: Iterable[int], threshold: int) -> Iterator[int]:
    for value in values:
        if value >= threshold:
            yield value


def first(values: Iterable[Any], count: int) -> Iterator[Any]:
    if count <= 0:
        return

    for value in values:
        yield value
        count -= 1

        if count <= 0:
            return


def average(values: Iterable[int]) -> float | None:
    total = 0
    count = 0

    for value in values:
        total += value
        count += 1

    if not total:
        return None

    return total / count
