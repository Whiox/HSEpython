def char_counts(text: str) -> dict[str, int]:
    count: dict[str, int] = {}

    for char in text:
        if char not in count:
            count[char] = 0
        count[char] += 1

    return count
