from collections.abc import Callable
from typing import Any


def linear(x: float, /, slope: float = 1.0, intercept: float = 0.0) -> float:
    return slope * x + intercept


def settings(*, host: str, port: int = 80) -> str:
    return f"{host}:{port}"


def mixed(a: int, b: int = 0, /, *, c: int = 0) -> int:
    return a + b + c


def move(distance: int, /, **options: Any) -> tuple[int, dict[str, Any]]:
    return distance, options


def call_with(func: Callable[..., Any], positional: list[Any], named: dict[str, Any]) -> Any:
    return func(*positional, **named)
