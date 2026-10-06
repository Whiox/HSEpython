import string
from collections import Counter


def letter_counts(text: str) -> Counter[str]:
    counter: Counter[str] = Counter("".join(text).lower())
    return Counter(
        {
            key: counter[key]
            for key in counter.keys()
            if key in string.ascii_lowercase + "абвгдеёжзийклмнопрст"
        }
    )


def top(text: str, count: int) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter(text)
    return counter.most_common(count)


def is_anagram(left: str, right: str) -> bool:
    return Counter(left.lower()) == Counter(right.lower())


def can_build(word: str, letters: str) -> bool:
    return Counter(word.lower()) <= Counter(letters.lower())


def missing(word: str, letters: str) -> Counter[str]:
    return Counter(word.lower()) - Counter(letters.lower())
