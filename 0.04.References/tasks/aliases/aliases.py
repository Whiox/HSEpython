from typing import Any


def same_object(left: Any, right: Any) -> bool:
    return left is right


def same_value(left: Any, right: Any) -> bool:
    return bool(left == right)


def describe(left: Any, right: Any) -> str:
    if same_object(left, right):
        return "один и тот же объект"
    elif same_value(left, right):
        return "равны, но это разные объекты"
    return "разные"


def shared_positions(left: list[Any], right: list[Any]) -> list[int]:
    return [index for index in range(len(left)) if left[index] is right[index]]


def distinct_objects(values: list[Any]) -> int:
    return len(set([id(value) for value in values]))
