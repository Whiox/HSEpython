from typing import Any


def merge_deep(base: dict[str, Any], patch: dict[str, Any]) -> dict[str, Any]:
    for key, value in patch.items():
        if isinstance(value, dict):
            if key in base.keys():
                base[key] = merge_deep(base[key], patch[key])
            else:
                base[key] = patch

        else:
            base[key] = value

    return base
