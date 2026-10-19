import json
from collections import Counter

# Значения, у которых в JSON своя запись, не совпадающая с str().
NAMED = {True: "true", False: "false", None: "null"}


def as_key(key: object) -> str:
    if isinstance(key, str):
        return key
    if key is None or isinstance(key, bool):
        return NAMED[key]
    if isinstance(key, int | float):
        return json.dumps(key, allow_nan=False)
    raise TypeError


def key_conflicts(mapping: dict[object, object]) -> list[str]:
    counter = Counter(as_key(key) for key in mapping)
    return sorted(key for key, count in counter.items() if count > 1)


def restored(value: object) -> object:
    data: object = json.loads(json.dumps(value))
    return data


def survives(value: object) -> bool:
    try:
        return restored(value) == value
    except TypeError, ValueError, OverflowError, RecursionError:
        return False
