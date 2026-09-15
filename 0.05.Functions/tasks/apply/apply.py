from collections.abc import Callable
from typing import Any


def compose(steps: list[Callable[[int], int]]) -> Callable[[int], int]:
    def pipeline(value: int) -> int:
        for step in steps:
            value = step(value)

        return value

    return pipeline


def partial(func: Callable[..., Any], *args: Any, **kwargs: Any) -> Callable[..., Any]:
    def mew_func(*mew_agrs: Any, **mew_kwagrs: Any) -> Any:
        return func(*(args + mew_agrs), **{**kwargs, **mew_kwagrs})

    return mew_func


def repeat(func: Callable[[int], int], times: int) -> Callable[[int], int]:
    def pipeline(value: int) -> int:
        for _ in range(times):
            value = func(value)

        return value

    return pipeline
