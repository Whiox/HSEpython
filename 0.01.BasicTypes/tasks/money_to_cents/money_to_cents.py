def money_to_cents(text: str) -> int:
    normalized = text.replace(",", ".").replace(" ", "")
    parts = normalized.split(".")
    first, second = parts
    return int(first + (second + "00")[:2])
