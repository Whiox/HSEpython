def collect(value: int, into: list[int] | None = None) -> list[int]:
    if into:
        new = into.copy()
        new.append(value)
        return new
    else:
        return [value]
