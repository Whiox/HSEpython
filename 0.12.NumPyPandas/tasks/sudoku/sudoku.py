import numpy as np
import numpy.typing as npt

# Поле судоку: 9x9, числа от 1 до 9, ноль — пустая клетка.
Grid = npt.NDArray[np.int8]
# Одна девятка: строка, столбец или квадрат, вытянутый в девять чисел.
Group = npt.NDArray[np.int8]

SIZE = 9
BLOCK = 3


def check(grid: Grid) -> None:
    if grid.shape != (9, 9) or not np.all((0 <= grid) & (grid <= 9)):
        raise ValueError
    if not np.issubdtype(grid.dtype, np.integer):
        raise ValueError


def rows(grid: Grid) -> Grid:
    check(grid)
    return grid


def columns(grid: Grid) -> Grid:
    check(grid)
    return grid.T


def blocks(grid: Grid) -> Grid:
    check(grid)
    return grid.reshape(3, 3, 3, 3).transpose(0, 2, 1, 3).reshape(9, 9)


def has_repeats(group: Group) -> bool:
    nums = group[group != 0]
    return bool(len(nums) != len(np.unique(nums)))


def mistakes(grid: Grid) -> list[str]:
    check(grid)
    result: list[str] = []

    for name, groups in (
        ("строка", rows(grid)),
        ("столбец", columns(grid)),
        ("блок", blocks(grid)),
    ):
        for index, group in enumerate(groups):
            if has_repeats(group):
                result.append(f"{name} {index + 1}")

    return result


def is_complete(grid: Grid) -> bool:
    check(grid)
    return bool(np.all(grid > 0))


def is_valid(grid: Grid) -> bool:
    check(grid)
    return not mistakes(grid) and is_complete(grid)
