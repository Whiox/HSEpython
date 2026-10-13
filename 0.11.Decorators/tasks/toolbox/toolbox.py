from collections.abc import Callable
from functools import wraps
from typing import Any


def first_line(text: str | None) -> str:
    if text is None:
        return ""

    for line in text.splitlines():
        if line.strip():
            return line.strip()

    return ""


def once(func: Callable[..., Any]) -> Any:
    result: Any = None

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal result

        if not wrapper.called:  # type: ignore[attr-defined]
            result = func(*args, **kwargs)
            wrapper.called = True  # type: ignore[attr-defined]

        return result

    def reset() -> None:
        nonlocal result
        result = None
        wrapper.called = False  # type: ignore[attr-defined]

    wrapper.called = False  # type: ignore[attr-defined]
    wrapper.reset = reset  # type: ignore[attr-defined]

    return wrapper


class Registry:
    """Набор команд, которые можно вызвать по имени."""

    def __init__(self) -> None:
        self.commands: dict[str, Callable[..., Any]] = {}
        self.summaries: dict[str, str] = {}

    def register(self, name: str, *, summary: str = "") -> Callable[[Callable[..., Any]], Any]:
        if not name.strip() or name in self.commands:
            raise ValueError

        def decorator(func: Callable[..., Any]) -> Any:
            if name in self.commands:
                raise ValueError

            self.commands[name] = func
            self.summaries[name] = summary or first_line(func.__doc__)

            return func

        return decorator

    def run(self, name: str, *args: Any, **kwargs: Any) -> Any:
        return self.commands[name](*args, **kwargs)

    def summary(self, name: str) -> str:
        return self.summaries[name]

    def names(self) -> list[str]:
        return list(self.commands)

    def help(self) -> str:
        return "\n".join(f"{name} — {self.summaries[name]}" for name in self.commands)

    def __len__(self) -> int:
        return len(self.commands)

    def __contains__(self, name: object) -> bool:
        return name in self.commands
