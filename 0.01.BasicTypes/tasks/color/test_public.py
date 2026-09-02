from color import color


def test_orange() -> None:
    assert color("#FF8800") == (255, 136, 0, 156, False)


def test_hash_is_optional() -> None:
    assert color("FF8800") == color("#FF8800")


def test_black_and_white() -> None:
    assert color("#FFFFFF") == (255, 255, 255, 255, False)
    assert color("#000000") == (0, 0, 0, 0, True)


def test_pure_channels() -> None:
    assert color("#FF0000")[:3] == (255, 0, 0)
    assert color("#00FF00")[:3] == (0, 255, 0)
    assert color("#0000FF")[:3] == (0, 0, 255)


def test_green_is_brighter_than_blue() -> None:
    assert color("#00FF00")[3] > color("#0000FF")[3]


def test_threshold_is_not_inclusive() -> None:
    assert color("#808080") == (128, 128, 128, 128, False)
