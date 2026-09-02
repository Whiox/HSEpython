def money_to_cents(text: str) -> int:
    normalized = text.replace(",", ".").replace(" ", "")
    parts = (normalized + ".").split(".")
    first = parts[0]
    second = parts[1]
    return int(first + (second + "00")[:2])
