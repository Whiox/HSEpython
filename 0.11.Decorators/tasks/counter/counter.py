from collections.abc import Callable


def make_counter(start: int = 0) -> Callable[[], int]:
    def counter() -> int:
        nonlocal start
        start += 1
        return start

    return counter


def make_adder(step: int) -> Callable[[int], int]:
    def adder(value: int) -> int:
        return step + value

    return adder


def make_multiplier(number: int) -> Callable[[int], int]:
    def mutiplier(value: int) -> int:
        return number * value

    return mutiplier


def multipliers(count: int) -> list[Callable[[int], int]]:
    if count < 0:
        raise ValueError
    return [make_multiplier(i) for i in range(0, count)]


def shared_counter(count: int) -> list[Callable[[], int]]:
    if count < 0:
        raise ValueError
    counter = make_counter(0)
    return [lambda: counter() for _ in range(count)]
