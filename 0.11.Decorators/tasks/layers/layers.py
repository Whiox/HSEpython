from collections.abc import Callable, Sequence
from functools import wraps
from typing import Any

Decorator = Callable[[Callable[..., Any]], Any]


def logged(log: list[str]) -> Decorator:
    def decorator(func: Callable[..., Any]) -> Any:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            arguments = [arg.__repr__() for arg in args]

            for name, value in kwargs.items():
                arguments.append(f"{name}={value!r}")

            log.append(f"→ {func.__name__}({', '.join(arguments)})")

            try:
                result = func(*args, **kwargs)
            except BaseException as e:
                log.append(f"× {func.__name__}: {type(e).__name__}")
                raise

            log.append(f"← {func.__name__} = {result!r}")
            return result

        return wrapper

    return decorator


def doubled(func: Callable[..., Any]) -> Any:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs) * 2

    return wrapper


def checked(func: Callable[..., Any]) -> Any:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        result = func(*args, **kwargs)
        if result < 0:
            raise ValueError(f"{func.__name__}")
        return result

    return wrapper


def apply(decorators: Sequence[Decorator], func: Callable[..., Any]) -> Any:
    for dec in reversed(decorators):
        func = dec(func)

    return func
