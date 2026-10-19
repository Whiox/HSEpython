from pathlib import Path

import numpy as np
import numpy.typing as npt
import pandas as pd

DATA = Path(__file__).parent / "global_population_stats_2024.csv"

COUNTRY = "Country"
YOUNG = "Population Aged 0 to 14 (%)"
OLD = "Population Aged 60 and Over (%)"
SEX_RATIO = "Sex ratio (males per 100 females)"

# По этим трём числам и решаем, похожи ли страны друг на друга.
FEATURES = [YOUNG, OLD, SEX_RATIO]


def check(matrix: npt.NDArray[np.float64]) -> None:
    if matrix.ndim != 2 or matrix.size == 0:
        raise ValueError


def load() -> pd.DataFrame:
    return pd.read_csv(DATA)


def features(table: pd.DataFrame, columns: list[str]) -> npt.NDArray[np.float64]:
    if not columns:
        raise ValueError
    return table[columns].to_numpy(dtype=np.float64)


def standardize(matrix: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]:
    check(matrix)
    std = np.std(matrix, axis=0)
    result = (matrix - np.mean(matrix, axis=0)) / np.where(std == 0, 1, std)
    result[:, np.all(matrix == matrix[0], axis=0)] = 0
    return result


def distances(matrix: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]:
    check(matrix)
    return np.sqrt(np.sum((matrix[:, None, :] - matrix[None, :, :]) ** 2, axis=2))


def most_similar(table: pd.DataFrame, country: str, count: int) -> list[str]:
    if count < 0:
        raise ValueError
    names = table[COUNTRY].tolist()
    if country not in names:
        raise KeyError

    matrix = distances(standardize(features(table, FEATURES)))
    index = names.index(country)
    order = np.argsort(matrix[index], kind="stable")
    return [names[i] for i in order if names[i] != country][:count]


def odd_one_out(table: pd.DataFrame, countries: list[str]) -> str:
    if len(countries) < 3:
        raise ValueError
    table_ = table.set_index(COUNTRY).loc[countries]
    matrix = standardize(features(table_, FEATURES))
    index = int(np.argmax(np.sum(distances(matrix), axis=1)))
    return countries[index]
