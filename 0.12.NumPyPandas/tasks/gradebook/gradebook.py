import numpy as np
import numpy.typing as npt

# Журнал: строки — студенты, столбцы — работы, значения — баллы.
Table = npt.NDArray[np.float64]


def check(table: Table) -> None:
    if table.ndim != 2 or np.any(table < 0) or table.size == 0:
        raise ValueError


def student_means(table: Table) -> npt.NDArray[np.float64]:
    check(table)
    return np.mean(table, axis=1)


def task_means(table: Table) -> npt.NDArray[np.float64]:
    check(table)
    return np.mean(table, axis=0)


def centred(table: Table) -> Table:
    check(table)
    return table - student_means(table)[:, None]


def scaled(table: Table) -> Table:
    check(table)
    maxim = np.max(table, axis=0)
    return table * 100 / np.where(maxim == 0, 1, maxim)


def best_student(table: Table) -> int:
    check(table)
    return int(np.argmax(student_means(table)))


def hardest_task(table: Table) -> int:
    check(table)
    return int(np.argmax(task_means(table))) + 1


def passed(table: Table, threshold: float) -> npt.NDArray[np.bool_]:
    check(table)
    return np.all(table > threshold, axis=1)
