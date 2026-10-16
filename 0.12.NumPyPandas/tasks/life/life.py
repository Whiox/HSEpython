import numpy as np
import numpy.typing as npt

# Поле: True — живая клетка, False — мёртвая.
Board = npt.NDArray[np.bool_]

ALIVE = "#"
DEAD = "."


def check(board: Board) -> None:
    if board.ndim != 2 or board.size == 0:
        raise ValueError


def from_text(lines: list[str]) -> Board:
    if not lines or not lines[0]:
        raise ValueError
    if any(len(line) != len(lines[0]) for line in lines):
        raise ValueError

    chars = np.array([list(line) for line in lines])

    if np.any((chars != ALIVE) & (chars != DEAD)):
        raise ValueError

    return np.asarray(chars == ALIVE, dtype=np.bool_)


def to_text(board: Board) -> list[str]:
    check(board)
    return ["".join(row) for row in np.where(board, ALIVE, DEAD)]


def neighbours(board: Board) -> npt.NDArray[np.int8]:
    check(board)

    h, w = board.shape
    pad = np.pad(board, 1)
    result = np.zeros(board.shape, dtype=np.int8)

    for row in range(3):
        for col in range(3):
            if row == 1 and col == 1:
                continue
            result += pad[row : row + h, col : col + w]

    return result


def step(board: Board) -> Board:
    check(board)
    count = neighbours(board)
    return np.asarray((count == 3) | (board & (count == 2)), dtype=np.bool_)


def run(board: Board, steps: int) -> Board:
    check(board)
    if steps < 0:
        raise ValueError

    result = board.copy()

    for _ in range(steps):
        result = step(result)

    return result
