from typing import Any

# Документ: словарь, значения которого — числа, строки, списки и такие же
# словари. Ничего другого внутри не встречается.
State = dict[str, Any]

# Метка «ключа не было». Обычный None не годится: None может быть значением.
MISSING = object()


def snapshot(state: State) -> State:
    raise NotImplementedError("Implement me")


def restore(state: State, saved: State) -> None:
    raise NotImplementedError("Implement me")


def object_ids(value: Any) -> set[int]:
    raise NotImplementedError("Implement me")


def shares_anything(left: Any, right: Any) -> bool:
    raise NotImplementedError("Implement me")


def changed(before: State, after: State) -> list[str]:
    raise NotImplementedError("Implement me")
