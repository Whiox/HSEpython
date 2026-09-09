def dedup_keeping_order(items: list[str]) -> list[str]:
    order: list[str] = []
    added: set[str] = set()

    for item in items:
        if item in added:
            continue
        added.add(item)
        order.append(item)

    return order
