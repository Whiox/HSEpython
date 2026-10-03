from collections import deque
from collections.abc import Iterable, Iterator


def windows(values: Iterable[int], size: int) -> Iterator[tuple[int, ...]]:
    if size <= 0:
        raise ValueError

    def generate() -> Iterator[tuple[int, ...]]:
        batch: deque[int] = deque(maxlen=size)

        for value in values:
            batch.append(value)

            if len(batch) == size:
                yield tuple(batch)

    return generate()


def averages(values: Iterable[int], size: int) -> Iterator[float]:
    for batch in windows(values, size):
        yield sum(batch) / len(batch)


def dedupe(values: Iterable[int]) -> Iterator[int]:
    last: int | None = None
    for value in values:
        if value != last:
            last = value
            yield value


def runs(values: Iterable[int]) -> Iterator[tuple[int, int]]:
    last = 0
    count = 0

    for value in values:
        if count == 0:
            last = value
            count = 1
        elif value == last:
            count += 1
        else:
            yield (last, count)
            last = value
            count = 1

    if count > 0:
        yield (last, count)
