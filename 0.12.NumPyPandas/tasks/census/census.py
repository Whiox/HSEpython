from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "global_population_stats_2024.csv"

YOUNG = "Population Aged 0 to 14 (%)"
OLD = "Population Aged 60 and Over (%)"
DENSITY = "Population density"
PEOPLE = "Population(in millions)"
WOMEN = "Female Population(in millions)"
COUNTRY = "Country"
SHARE = "Female share (%)"
BAND = "Density band"


def load() -> pd.DataFrame:
    return pd.read_csv(DATA)


def add_female_share(table: pd.DataFrame) -> pd.DataFrame:
    table_ = table.copy()
    table_[SHARE] = table_[WOMEN] / table_[PEOPLE] * 100
    return table_


def youngest(table: pd.DataFrame, count: int) -> pd.DataFrame:
    if count < 0:
        raise ValueError
    table_ = table[[COUNTRY, YOUNG]].sort_values(YOUNG, ascending=False, kind="stable")
    return table_.head(count).reset_index(drop=True)


def ageing(table: pd.DataFrame, share: float, population: float) -> list[str]:
    mask = (table[OLD] > share) & (table[PEOPLE] > population)
    return table.loc[mask].sort_values(OLD, ascending=False)[COUNTRY].tolist()


def lookup(table: pd.DataFrame, countries: list[str]) -> pd.DataFrame:
    return table.set_index(COUNTRY).loc[countries]


def band(table: pd.DataFrame) -> pd.Series:
    result = pd.Series("плотно", index=table.index, name=BAND)
    result.loc[table[DENSITY] <= 200] = "средне"
    result.loc[table[DENSITY] <= 50] = "просторно"
    return result


def summary(table: pd.DataFrame) -> pd.DataFrame:
    table_ = table.copy()
    table_[BAND] = band(table)
    result = table_.groupby(BAND).agg(
        countries=(COUNTRY, "count"),
        people=(PEOPLE, "sum"),
        old_share=(OLD, "mean"),
    )
    return result.sort_values("countries", ascending=False)
