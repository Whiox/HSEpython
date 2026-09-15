def collect(value: int, into: list[int] | None = None) -> list[int]:
    if into is None:
        into = []

    into.append(value)
    return into
