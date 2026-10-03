from typing import Any


class Dealer:
    """Итератор: выдаёт карты по одной и помнит, сколько уже выдал."""

    def __init__(self, cards: list[str]) -> None:
        self.cards: list[str] = cards.copy()
        self.dealt: int = 0

    def __iter__(self) -> Dealer:
        return self

    def __next__(self) -> str:
        if self.dealt + 1 > len(self.cards):
            raise StopIteration
        self.dealt += 1
        return self.cards[self.dealt - 1]

    def __repr__(self) -> str:
        return f"Dealer(выдано {self.dealt} из {len(self.cards)})"


class Deck:
    """Итерируемый объект: на каждый перебор выдаёт нового раздающего."""

    def __init__(self, cards: list[str]) -> None:
        self.cards: list[str] = cards.copy()

    def __iter__(self) -> Dealer:
        return Dealer(self.cards)

    def __len__(self) -> int:
        return len(self.cards)

    def __repr__(self) -> str:
        return f"Deck({self.cards})"


def is_iterable(value: Any) -> bool:
    try:
        iter(value)
        return True
    except TypeError:
        return False


def is_iterator(value: Any) -> bool:
    try:
        return iter(value) is value
    except TypeError:
        return False
