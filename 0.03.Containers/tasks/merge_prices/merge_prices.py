def merge_prices(base: dict[str, int], updates: dict[str, int]) -> dict[str, int]:
    prices: dict[str, int] = {}

    for key in base.keys():
        prices[key] = base[key]

    for key in updates.keys():
        prices[key] = updates[key]

    return prices
