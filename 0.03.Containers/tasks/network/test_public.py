from network import network

FRIENDS = {
    "Аня": {"Боря", "Вера"},
    "Боря": {"Аня", "Глеб"},
    "Вера": {"Аня", "Глеб", "Дима"},
    "Глеб": {"Боря", "Вера"},
    "Дима": {"Вера"},
    "Женя": {"Аня"},
}


def test_anya() -> None:
    assert network(FRIENDS, "Аня") == (["Боря", "Вера"], ["Глеб", "Дима"], ["Женя"])


def test_dima() -> None:
    assert network(FRIENDS, "Дима") == (["Вера"], ["Аня", "Глеб"], [])


def test_one_sided_link() -> None:
    assert network(FRIENDS, "Женя") == (["Аня"], ["Боря", "Вера"], [])


def test_person_without_friends() -> None:
    assert network({"Аня": set(), "Боря": {"Аня"}}, "Аня") == ([], [], ["Боря"])


def test_lists_are_sorted() -> None:
    own, second, incoming = network(FRIENDS, "Вера")
    assert own == sorted(own)
    assert second == sorted(second)
    assert incoming == sorted(incoming)
