import heapq
from collections.abc import Iterable


def top(scores: Iterable[int], count: int) -> list[int]:
    if count < 0:
        raise ValueError
    return heapq.nlargest(count, scores)


def worst(scores: Iterable[int], count: int) -> list[int]:
    if count < 0:
        raise ValueError
    return heapq.nsmallest(count, scores)


class Leaderboard:
    """Таблица рекордов: держит только лучшие `size` результатов."""

    def __init__(self, size: int) -> None:
        if size < 1:
            raise ValueError
        self.size: int = size
        self.data: list[int] = []

    def add(self, score: int) -> bool:
        if len(self.data) < self.size:
            heapq.heappush(self.data, score)
            return True

        if score > self.data[0]:
            heapq.heapreplace(self.data, score)
            return True

        return False

    def cutoff(self) -> int | None:
        return worst(self.data, 1)[0] if self.data else None

    def best(self) -> list[int]:
        return sorted(self.data, reverse=True)

    def __len__(self) -> int:
        return len(self.data)

    def __repr__(self) -> str:
        return f"Leaderboard({self.size}, {self.best()!r})"
