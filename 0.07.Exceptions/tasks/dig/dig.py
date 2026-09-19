from typing import Any


def dig(data: Any, path: list[Any], default: Any = None) -> Any:
    current = data

    try:
        for step in path:
            current = current[step]
    except LookupError, TypeError:
        return default

    return current


def has_path(data: Any, path: list[Any]) -> bool:
    flag = object()
    return dig(data, path, flag) is not flag


def flatten(data: Any, paths: dict[str, list[Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    flag = object()

    for name, path in paths.items():
        value = dig(data, path, flag)
        if value is not flag:
            result[name] = value

    return result
