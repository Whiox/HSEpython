total = 0


def add(value: int) -> int:
    global total

    total += value
    return total


def reset() -> None:
    global total

    total = 0


def extend_in_place(values: list[int], extra: list[int]) -> None:
    values.extend(extra)


def rebind(values: list[int], extra: list[int]) -> list[int]:
    values = values + extra
    return values


def extend_copy(values: list[int], extra: list[int]) -> list[int]:
    return values + extra
