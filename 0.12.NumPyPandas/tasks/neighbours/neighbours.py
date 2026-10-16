import numpy as np
import numpy.typing as npt

# Набор точек: строка — точка, столбцы — её координаты.
Points = npt.NDArray[np.float64]


def check(points: Points, others: Points | None = None) -> None:
    if points.ndim != 2 or points.size == 0:
        raise ValueError
    if others is not None and points.shape[1] != others.shape[1]:
        raise ValueError


def distances(points: Points, others: Points) -> npt.NDArray[np.float64]:
    check(points, others)
    return np.sqrt(np.sum((points[:, np.newaxis, :] - others[np.newaxis, :, :]) ** 2, axis=2))


def nearest(points: Points, others: Points) -> npt.NDArray[np.intp]:
    check(points, others)
    return np.argmin(distances(points, others), axis=1)


def within(points: Points, others: Points, radius: float) -> npt.NDArray[np.bool_]:
    if radius < 0:
        raise ValueError
    return distances(points, others) <= radius


def closest_pair(points: Points) -> tuple[int, int]:
    if len(points) < 2:
        raise ValueError
    matrix = distances(points, points)
    np.fill_diagonal(matrix, np.inf)

    index = int(np.argmin(matrix))
    return (index // len(points), index % len(points))


def farthest_from_all(points: Points, others: Points) -> int:
    return int(np.argmax(np.min(distances(points, others), axis=1)))
