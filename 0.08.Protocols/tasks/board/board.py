from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class Pinnable(Protocol):
    """Всё, что можно повесить на доску объявлений."""

    def title(self) -> str: ...

    def lines(self) -> list[str]: ...


class Note:
    """Записка. Наследоваться от Pinnable не нужно и нельзя."""

    def __init__(self, title: str, text: str) -> None:
        self._title: str = title
        self._text: str = text

    def title(self) -> str:
        return self._title

    def lines(self) -> list[str]:
        return [line.strip() for line in self._text.splitlines() if line.strip()]


def render(item: Pinnable) -> str:
    result = [item.title()]

    for line in item.lines():
        result.append(f"- {line}")

    return "\n".join(result)


def pin_all(items: list[Any]) -> list[str]:
    return [render(item) for item in items if isinstance(item, Pinnable)]


def broken_pins(items: list[Any]) -> list[int]:
    broken: list[int] = []

    for index, item in enumerate(items):
        if isinstance(item, Pinnable):
            try:
                render(item)
            except Exception:
                broken.append(index)

    return broken
