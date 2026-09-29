from collections import abc
from typing import Any

# Кортеж готов, менять его не нужно — только пользоваться.
CHECKED: tuple[Any, ...] = (
    abc.Sized,
    abc.Iterable,
    abc.Container,
    abc.Hashable,
    abc.Callable,
    abc.Sequence,
    abc.MutableSequence,
    abc.Mapping,
    abc.MutableMapping,
    abc.Set,
)


def looks_like(value: Any, *names: str) -> bool:
    return all(hasattr(value, name) for name in names)


def is_hashable(value: Any) -> bool:
    try:
        hash(value)
        return True
    except TypeError:
        return False


def abc_names(value: Any) -> set[str]:
    return set(name.__name__ for name in CHECKED if isinstance(value, name))


def hash_promise_broken(value: Any) -> bool:
    if not isinstance(value, abc.Hashable):
        return False
    try:
        hash(value)
        return False
    except TypeError:
        return True
