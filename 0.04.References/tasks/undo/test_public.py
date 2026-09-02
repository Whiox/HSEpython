from typing import Any

from undo import changed, object_ids, restore, shares_anything, snapshot


def document() -> dict[str, Any]:
    return {"title": "План", "tags": ["дом", "работа"], "meta": {"views": 3}}


def test_snapshot_equals_but_shares_nothing() -> None:
    doc = document()
    saved = snapshot(doc)
    assert saved == doc
    assert not shares_anything(doc, saved)


def test_shallow_copy_shares() -> None:
    doc = document()
    assert shares_anything(doc, dict(doc))


def test_changed_lists_edited_keys() -> None:
    doc = document()
    saved = snapshot(doc)
    doc["tags"].append("срочно")
    doc["title"] = "План Б"
    assert changed(saved, doc) == ["tags", "title"]


def test_restore_keeps_the_same_object() -> None:
    doc = document()
    saved = snapshot(doc)
    view = doc
    doc["title"] = "План Б"
    restore(doc, saved)
    assert doc == saved
    assert view is doc
    assert view == saved


def test_snapshot_survives_edits_after_restore() -> None:
    doc = document()
    saved = snapshot(doc)
    restore(doc, saved)
    doc["tags"].append("ещё")
    assert saved["tags"] == ["дом", "работа"]


def test_object_ids_basics() -> None:
    assert object_ids(5) == set()
    assert object_ids("текст") == set()
    assert len(object_ids({"a": [1, 2]})) == 2


def test_changed_notices_a_new_key() -> None:
    assert changed({"a": 1}, {"a": 1, "b": 2}) == ["b"]
