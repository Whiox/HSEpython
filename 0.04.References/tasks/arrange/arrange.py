from typing import Any

# Запись — словарь с одинаковым набором полей у всех записей списка.
Record = dict[str, Any]
# Порядок сортировки: поле и признак «по убыванию», от главного к последнему.
Order = list[tuple[str, bool]]


def collect(records: list[Record], field: str) -> list[Any]:
    raise NotImplementedError("Implement me")


def where(records: list[Record], field: str, value: Any) -> list[Record]:
    raise NotImplementedError("Implement me")


def arrange(records: list[Record], order: Order) -> list[Record]:
    raise NotImplementedError("Implement me")


def arrange_in_place(records: list[Record], order: Order) -> None:
    raise NotImplementedError("Implement me")
