from human_size import human_size


def test_the_missing_gigabytes() -> None:
    assert human_size(500_000_000_000) == ("465.7 ГиБ", "500.0 ГБ")


def test_kilobyte_boundary() -> None:
    assert human_size(1024) == ("1.0 КиБ", "1.0 КБ")
    assert human_size(1536) == ("1.5 КиБ", "1.5 КБ")


def test_bytes_have_no_fraction() -> None:
    assert human_size(999) == ("999 Б", "999 Б")
    assert human_size(0) == ("0 Б", "0 Б")


def test_systems_diverge_at_a_thousand() -> None:
    assert human_size(1000) == ("1000 Б", "1.0 КБ")


def test_terabyte() -> None:
    assert human_size(2**40) == ("1.0 ТиБ", "1.1 ТБ")


def test_units_run_out() -> None:
    assert human_size(10**18) == ("888.2 ПиБ", "1000.0 ПБ")
