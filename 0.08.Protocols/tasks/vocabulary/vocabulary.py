from collections.abc import Iterator, MutableMapping
from typing import Any


class Vocabulary(MutableMapping[str, str]):
    def __init__(self, words: Any = ()) -> None:
        self.words: dict[str, str] = {}
        self.update(words)

    @staticmethod
    def normalize(word: str) -> str:
        return word.strip().lower()

    def __getitem__(self, word: str) -> str:
        return self.words[self.normalize(word)]

    def __setitem__(self, word: str, translation: str) -> None:
        if not self.normalize(word):
            raise ValueError

        self.words[self.normalize(word)] = self.normalize(translation)

    def __delitem__(self, word: str) -> None:
        self.words.__delitem__(self.normalize(word))

    def __iter__(self) -> Iterator[str]:
        return iter(self.words)

    def __len__(self) -> int:
        return len(self.words)

    def __repr__(self) -> str:
        return f"Vocabulary({self.words!r})"
