from duplicates import duplicates


def test_two_groups_merge_through_a_third_pair() -> None:
    pairs = [("аня@mail", "аня@work"), ("иван@mail", "иван@work"), ("аня@work", "иван@mail")]
    assert duplicates(pairs) == [frozenset({"аня@mail", "аня@work", "иван@mail", "иван@work"})]


def test_unrelated_pairs_stay_apart() -> None:
    assert duplicates([("a", "b"), ("c", "d")]) == [frozenset({"a", "b"}), frozenset({"c", "d"})]


def test_last_pair_links_both() -> None:
    assert duplicates([("a", "b"), ("c", "d"), ("b", "c")]) == [frozenset({"a", "b", "c", "d"})]


def test_empty() -> None:
    assert duplicates([]) == []


def test_self_pair() -> None:
    assert duplicates([("a", "a")]) == [frozenset({"a"})]


def test_repeated_pairs_change_nothing() -> None:
    assert duplicates([("a", "b"), ("b", "a"), ("a", "b")]) == [frozenset({"a", "b"})]


def test_groups_are_frozensets() -> None:
    assert all(isinstance(group, frozenset) for group in duplicates([("a", "b")]))
