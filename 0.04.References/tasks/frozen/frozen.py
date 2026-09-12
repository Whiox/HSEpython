from typing import Any

# Значения, которые нельзя изменить: их считаем «замороженными» сами по себе.
ATOMS = (int, float, complex, bool, str, bytes, type(None))
ACTIVE = (list, set, dict, bytearray)


def is_frozen(value: Any) -> bool:
    if type(value) in ATOMS:
        return True
    elif type(value) in ACTIVE:
        return False
    return all(is_frozen(val) for val in value)


def mutable_parts(value: Any, path: tuple[int, ...] = ()) -> list[tuple[int, ...]]:
    if type(value) in ACTIVE:
        return [path]
    if type(value) in ATOMS:
        return []

    result: list[tuple[int, ...]] = []
    for index, val in enumerate(value):
        result.extend(mutable_parts(val, path + (index,)))

    return result


def freeze(value: Any) -> Any:
    if type(value) in (tuple, list):
        return tuple(freeze(item) for item in value)
    return value


def thaw(value: Any) -> Any:
    if type(value) in (tuple, list):
        return [thaw(item) for item in value]
    return value
