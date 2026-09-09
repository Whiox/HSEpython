def top_n(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    words = list(counts.items())

    words.sort(key=lambda x: x[0])
    words.sort(key=lambda x: x[1], reverse=True)

    return words[:n]
