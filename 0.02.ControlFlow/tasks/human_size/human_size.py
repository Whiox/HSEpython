# Двоичные единицы растут по 1024, десятичные — по 1000.
BINARY = ("Б", "КиБ", "МиБ", "ГиБ", "ТиБ", "ПиБ")
DECIMAL = ("Б", "КБ", "МБ", "ГБ", "ТБ", "ПБ")


def human_size(size: int) -> tuple[str, str]:
    raise NotImplementedError("Implement me")
