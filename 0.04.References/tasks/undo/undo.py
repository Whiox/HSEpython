from copy import deepcopy
from typing import Any

# Документ: словарь, значения которого — числа, строки, списки и такие же
# словари. Ничего другого внутри не встречается.
State = dict[str, Any]

# Метка «ключа не было». Обычный None не годится: None может быть значением.
MISSING = object()


def snapshot(state: State) -> State:
    return deepcopy(state)


def restore(state: State, saved: State) -> None:
    copy_saved = deepcopy(saved)
    state.clear()
    state.update(copy_saved)


def object_ids(value: Any) -> set[int]:
    if not isinstance(value, (list, dict)):
        return set()

    ids = set()
    ids.add(id(value))
    if isinstance(value, (list)):
        for val in value:
            ids = ids | object_ids(val)

    if isinstance(value, dict):
        for val in value.values():
            ids = ids | object_ids(val)

    return ids


def shares_anything(left: Any, right: Any) -> bool:
    return bool(object_ids(left) & object_ids(right))


def changed(before: State, after: State) -> list[str]:
    return sorted(
        key
        for key in before.keys() | after.keys()
        if before.get(key, MISSING) != after.get(key, MISSING)
    )
