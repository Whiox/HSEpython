from collections.abc import Iterable, Iterator, Set


class Tags(Set[str]):
    def __init__(self, *names: str) -> None:
        n_names = frozenset(map(self.normalize, names))

        if "" in n_names:
            raise ValueError

        self.names: frozenset[str] = n_names

    @staticmethod
    def normalize(name: str) -> str:
        return name.strip().lower()

    @classmethod
    def of(cls, names: Iterable[str]) -> Tags:
        return Tags(*names)

    # В stdlib метод объявлен свободнее, чем нужно нам: он обещает вернуть
    # любое множество, а мы сужаем результат до Tags — отсюда type: ignore.
    @classmethod
    def _from_iterable(cls, iterable: Iterable[str]) -> Tags:  # type: ignore[override]
        return Tags(*iterable)

    def __contains__(self, name: object) -> bool:
        if not isinstance(name, str):
            return False
        return self.normalize(name) in self.names

    def __iter__(self) -> Iterator[str]:
        return iter(sorted(self.names))

    def __len__(self) -> int:
        return len(self.names)

    def __hash__(self) -> int:
        return hash(self.names)

    def __repr__(self) -> str:
        tags = list(sorted(self.names))
        return f"Tags({tags.__repr__().strip('[]')})"
