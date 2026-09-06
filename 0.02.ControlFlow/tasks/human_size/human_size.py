# Двоичные единицы растут по 1024, десятичные — по 1000.
BINARY = ("Б", "КиБ", "МиБ", "ГиБ", "ТиБ", "ПиБ")
DECIMAL = ("Б", "КБ", "МБ", "ГБ", "ТБ", "ПБ")


def human_size(size: int) -> tuple[str, str]:
    name_binary: str = BINARY[0]
    name_decimal: str = DECIMAL[0]

    size_binary: float = size
    size_decimal: float = size

    for bin, dec in zip(BINARY[1:], DECIMAL[1:], strict=True):
        if size_decimal >= 1000:
            name_decimal = dec
            size_decimal = size_decimal / 1000

        if size_binary >= 1024:
            name_binary = bin
            size_binary = size_binary / 1024

    binary: str = f"{size} Б" if name_binary == "Б" else f"{size_binary:.1f} {name_binary}"
    decimal: str = f"{size} Б" if name_decimal == "Б" else f"{size_decimal:.1f} {name_decimal}"

    return binary, decimal
