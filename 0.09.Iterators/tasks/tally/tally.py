from collections import defaultdict
from collections.abc import Generator, Iterable


def tally() -> Generator[dict[str, int], str | None, None]:
    votes: defaultdict[str, int] = defaultdict(int)
    while True:
        message = yield dict(votes)

        if message is None:
            return

        votes[message] += 1


def feed(votes: Iterable[str]) -> dict[str, int]:
    counter = tally()

    try:
        counts = next(counter)

        for name in votes:
            counts = counter.send(name)

        return counts
    finally:
        counter.close()


def leaders(votes: Iterable[str]) -> Generator[str | None, None, None]:
    results: defaultdict[str, int] = defaultdict(int)

    for name in votes:
        results[name] += 1

        leader: tuple[str | None, int] = (None, 0)

        for key, value in results.items():
            if value > leader[1]:
                leader = (key, value)
            elif value == leader[1]:
                leader = (None, value)

        yield leader[0]
