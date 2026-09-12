from typing import Any

# Запись — словарь с одинаковым набором полей у всех записей списка.
Record = dict[str, Any]
# Порядок сортировки: поле и признак «по убыванию», от главного к последнему.
Order = list[tuple[str, bool]]


def collect(records: list[Record], field: str) -> list[Any]:
    return [record[field] for record in records]


def where(records: list[Record], field: str, value: Any) -> list[Record]:
    return [record for record in records if record[field] == value]


def arrange(records: list[Record], order: Order) -> list[Record]:
    new_records = records.copy()

    for param, ascending in order[::-1]:
        new_records.sort(key=lambda x: x[param], reverse=ascending)

    return new_records


def arrange_in_place(records: list[Record], order: Order) -> None:
    for (param, ascending) in order[::-1]:
        records.sort(key=lambda x: x[param], reverse=ascending)
