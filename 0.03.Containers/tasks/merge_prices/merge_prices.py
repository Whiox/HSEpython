def merge_prices(base: dict[str, int], updates: dict[str, int]) -> dict[str, int]:
    for key in updates.keys():
        base[key] = updates[key]

    return base
