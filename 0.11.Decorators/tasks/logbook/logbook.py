from collections.abc import Callable
from functools import wraps
from typing import Any


def describe(*args: Any, **kwargs: Any) -> str:
    result: list[str] = [agr.__repr__() for agr in args]

    for name, value in kwargs.items():
        result.append(f"{name}={value!r}")

    return ", ".join(result)


# Атрибуты, дописанные функции, mypy не видит. Если будете проверять решение
# типами, на таких строках понадобится `# type: ignore[attr-defined]`.
def traced(func: Callable[..., Any]) -> Any:
    calls: int = 0
    history: list[str] = []

    @wraps(func)
    def wrapper(*agrs: Any, **kwargs: Any) -> Any:
        nonlocal calls
        calls += 1
        wrapper.calls = calls  # type: ignore[attr-defined]

        call = f"{func.__name__}({describe(*agrs, **kwargs)})"

        try:
            result = func(*agrs, **kwargs)
        except BaseException as e:
            history.append(f"{call} -> {type(e).__name__}")
            raise

        history.append(f"{call} -> {result!r}")
        return result

    def reset() -> None:
        nonlocal calls
        calls = 0
        wrapper.calls = calls  # type: ignore[attr-defined]
        history.clear()

    wrapper.calls = calls  # type: ignore[attr-defined]
    wrapper.history = history  # type: ignore[attr-defined]
    wrapper.reset = reset  # type: ignore[attr-defined]

    return wrapper
