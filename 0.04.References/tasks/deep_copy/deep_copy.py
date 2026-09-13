from typing import Any


def deep_copy(value: Any) -> Any:
    memory: dict[int, Any] = {}

    def copy(obj: Any) -> Any:
        if not isinstance(obj, (list, dict)):
            return obj

        if id(obj) in memory:
            return memory[id(obj)]

        copied = obj.copy()
        memory[id(obj)] = copied

        if isinstance(copied, list):
            for index, item in enumerate(copied):
                copied[index] = copy(item)

        if isinstance(copied, dict):
            for key, value in copied.items():
                copied[copy(key)] = copy(value)

        return copied

    return copy(value)
