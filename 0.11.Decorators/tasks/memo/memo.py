from collections import OrderedDict
from collections.abc import Callable
from functools import wraps
from typing import Any


class Memo:
    """Класс-декоратор: запоминает результаты по аргументам."""

    def __init__(self, size: int | None = None) -> None:
        if isinstance(size, int) and size < 1:
            raise ValueError
        self.size: int | None = size

    @staticmethod
    def key(*args: Any, **kwargs: Any) -> Any:
        return args, tuple(sorted(kwargs.items()))

    def __call__(self, func: Callable[..., Any]) -> Any:
        cache: OrderedDict[Any, Any] = OrderedDict()

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = self.key(*args, **kwargs)

            if key in cache:
                wrapper.hits += 1  # type: ignore[attr-defined]
                return cache[key]

            wrapper.misses += 1  # type: ignore[attr-defined]
            result = func(*args, **kwargs)
            cache[key] = result

            if self.size is not None and len(cache) > self.size:
                cache.popitem(last=False)

            return result

        def cache_size() -> int:
            return len(cache)

        def cache_clear() -> None:
            cache.clear()
            wrapper.hits = 0  # type: ignore[attr-defined]
            wrapper.misses = 0  # type: ignore[attr-defined]

        wrapper.hits = 0  # type: ignore[attr-defined]
        wrapper.misses = 0  # type: ignore[attr-defined]

        wrapper.cache_size = cache_size  # type: ignore[attr-defined]
        wrapper.cache_clear = cache_clear  # type: ignore[attr-defined]

        return wrapper
