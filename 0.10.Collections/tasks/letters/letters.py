from collections import Counter


def letter_counts(text: str) -> Counter[str]:
    counter: Counter[str] = Counter("".join(text).lower())
    return Counter({key: counter[key] for key in counter.keys() if key.isalpha()})


def top(text: str, count: int) -> list[tuple[str, int]]:
    return letter_counts(text).most_common(count)


def is_anagram(left: str, right: str) -> bool:
    return letter_counts(left) == letter_counts(right)


def can_build(word: str, letters: str) -> bool:
    return letter_counts(word) <= letter_counts(letters)


def missing(word: str, letters: str) -> Counter[str]:
    return letter_counts(word) - letter_counts(letters)
