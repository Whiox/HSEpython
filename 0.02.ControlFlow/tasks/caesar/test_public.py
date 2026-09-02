from caesar import caesar


def test_latin_shift() -> None:
    assert caesar("Hello, World!", 3) == "Khoor, Zruog!"


def test_decrypt_with_negative_shift() -> None:
    assert caesar("Khoor, Zruog!", -3) == "Hello, World!"


def test_alphabet_wraps_around() -> None:
    assert caesar("xyz", 3) == "abc"
    assert caesar("abc", -1) == "zab"


def test_russian() -> None:
    assert caesar("Привет, мир!", 5) == "Фхнзкч, снх!"


def test_yo_stays() -> None:
    assert caesar("ёж", 1) == "ёз"


def test_zero_and_full_circle() -> None:
    assert caesar("шифр 2026 года", 0) == "шифр 2026 года"
    assert caesar("abc", 26) == "abc"
