from typing import Any


class Longer:
    def __init__(self, limit: int) -> None:
        self.limit: int = limit

    def __call__(self, text: str) -> bool:
        return len(text) > self.limit

    def __repr__(self) -> str:
        return f"Longer({self.limit})"


class NoWords:
    def __init__(self, words: list[str]) -> None:
        self.words: list[str] = words.copy()

    def __call__(self, text: str) -> bool:
        return all(word.lower() not in text.lower() for word in self.words)

    def __repr__(self) -> str:
        return f"NoWords({self.words!r})"


def is_rule(value: Any) -> bool:
    return callable(value)


def broken_rules(text: str, rules: list[Any]) -> list[int]:
    numbers = []

    for index, rule in enumerate(rules):
        if is_rule(rule) and not rule(text):
            numbers.append(index)

    return numbers


def accepted(texts: list[str], rules: list[Any]) -> list[str]:
    good_texts: list[str] = []

    for text in texts:
        is_good_text = True

        for rule in rules:
            if is_rule(rule) and not rule(text):
                is_good_text = False
                break

        if is_good_text:
            good_texts.append(text)

    return good_texts
