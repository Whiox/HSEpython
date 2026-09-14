from typing import Any


def merge_deep(base: dict[str, Any], patch: dict[str, Any]) -> dict[str, Any]:
    result = base.copy()

    for key, value in patch.items():
        if isinstance(result.get(key), dict) and isinstance(value, dict):
            if key in base.keys():
                result[key] = merge_deep(result[key], patch[key])
            else:
                result[key] = value

        else:
            result[key] = value

    return result
