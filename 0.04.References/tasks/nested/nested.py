from typing import Any

# Вложенные данные: числа и списки таких же данных, без циклов.
Data = int | list[Any]


def total(data: Data) -> int:
    if isinstance(data, int):
        return data
    return sum(total(val) for val in data)


def depth(data: Data) -> int:
    if isinstance(data, int):
        return 0
    return 1 + max(list(depth(val) for val in data) + [0])


def flatten(data: Data) -> list[int]:
    if isinstance(data, int):
        return [data]

    result: list[int] = []
    for val in data:
        result.extend(flatten(val))

    return result


def count_lists(data: Data) -> int:
    if isinstance(data, int):
        return 0
    return sum(count_lists(val) for val in data) + 1


def find(data: Data, target: int) -> list[int] | None:
    if isinstance(data, int):
        return [] if data == target else None

    for index, value in enumerate(data):
        path = find(value, target)
        if path is not None:
            return [index] + path

    return None
