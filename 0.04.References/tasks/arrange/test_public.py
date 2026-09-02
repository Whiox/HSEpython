from arrange import Record, arrange, arrange_in_place, collect, where


def files() -> list[Record]:
    return [
        {"тип": "pdf", "размер": 240, "имя": "отчёт"},
        {"тип": "jpg", "размер": 1800, "имя": "фото"},
        {"тип": "pdf", "размер": 1800, "имя": "план"},
        {"тип": "pdf", "размер": 90, "имя": "смета"},
    ]


def test_two_fields_opposite_directions() -> None:
    ordered = arrange(files(), [("тип", False), ("размер", True)])
    assert [(r["тип"], r["размер"]) for r in ordered] == [
        ("jpg", 1800),
        ("pdf", 1800),
        ("pdf", 240),
        ("pdf", 90),
    ]


def test_arrange_does_not_touch_the_original() -> None:
    data = files()
    arrange(data, [("размер", False)])
    assert collect(data, "имя") == ["отчёт", "фото", "план", "смета"]


def test_single_field() -> None:
    assert collect(arrange(files(), [("размер", False)]), "имя") == [
        "смета",
        "отчёт",
        "фото",
        "план",
    ]


def test_collect_and_where() -> None:
    data = files()
    assert collect(data, "имя") == ["отчёт", "фото", "план", "смета"]
    assert collect(where(data, "тип", "pdf"), "имя") == ["отчёт", "план", "смета"]


def test_in_place_changes_the_same_object() -> None:
    data = files()
    view = data
    assert arrange_in_place(data, [("имя", False)]) is None
    assert collect(view, "имя") == ["отчёт", "план", "смета", "фото"]


def test_empty_order_keeps_everything() -> None:
    data = files()
    assert collect(arrange(data, []), "имя") == collect(data, "имя")
