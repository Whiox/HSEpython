from collections.abc import Callable
from functools import wraps
from typing import Any

# Декоратор — это то, что принимает функцию и возвращает замену для неё.
Decorator = Callable[[Callable[..., Any]], Any]


def at_most(times: int) -> Decorator:
    if times < 0:
        raise ValueError

    def decorator(func: Callable[..., Any]) -> Any:
        remaining: int = times

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            nonlocal remaining
            if remaining == 0:
                raise RuntimeError(f"{func.__name__}: попытки исчерпаны")

            remaining -= 1
            wrapper.remaining = remaining  # type: ignore[attr-defined]

            return func(*args, **kwargs)

        wrapper.remaining = remaining  # type: ignore[attr-defined]
        return wrapper

    return decorator


def default_on_error(value: Any, *errors: type[BaseException]) -> Decorator:
    if not errors:
        raise ValueError

    def decorator(func: Callable[..., Any]) -> Any:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except errors:
                return value

        return wrapper

    return decorator


def clamped(low: int, high: int) -> Decorator:
    if low > high:
        raise ValueError

    def decorator(func: Callable[..., Any]) -> Any:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return max(low, min(high, func(*args, **kwargs)))

        return wrapper

    return decorator
