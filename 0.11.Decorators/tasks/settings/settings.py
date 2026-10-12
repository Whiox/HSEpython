from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any


@contextmanager
def temporary(config: dict[str, Any], key: str, value: Any) -> Iterator[dict[str, Any]]:
    missing: object = object()
    old: Any = config.get(key, missing)
    config[key] = value

    try:
        yield config
    finally:
        if old is missing:
            config.pop(key, None)
        else:
            config[key] = old


@contextmanager
def section(log: list[str], name: str) -> Iterator[None]:
    log.append(f"начало: {name}")

    try:
        yield
    finally:
        log.append(f"конец: {name}")


@contextmanager
def muted(*errors: type[BaseException]) -> Iterator[list[BaseException]]:
    caught: list[BaseException] = []

    try:
        yield caught
    except errors as e:
        caught.append(e)
