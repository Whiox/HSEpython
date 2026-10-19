from math import isfinite

# Символы, у которых в JSON есть короткая запись.
ESCAPES = {
    '"': '\\"',
    "\\": "\\\\",
    "\n": "\\n",
    "\r": "\\r",
    "\t": "\\t",
    "\b": "\\b",
    "\f": "\\f",
}


def dump_string(text: str) -> str:
    result: list[str] = []
    for char in text:
        if char in ESCAPES:
            result.append(ESCAPES[char])
        elif ord(char) < 32:
            result.append(f"\\u{ord(char):04x}")
        else:
            result.append(char)
    return '"' + "".join(result) + '"'


def encode(value: object, sort_keys: bool, parents: set[int], result: list[str]) -> None:
    if value is None:
        result.append("null")
        return
    if isinstance(value, bool):
        result.append("true" if value else "false")
        return
    if isinstance(value, str):
        result.append(dump_string(value))
        return
    if isinstance(value, int):
        result.append(int.__repr__(value))
        return
    if isinstance(value, float):
        if not isfinite(value):
            raise ValueError
        result.append(float.__repr__(value))
        return
    if not isinstance(value, list | dict):
        raise TypeError

    index = id(value)
    if index in parents:
        raise ValueError
    parents.add(index)

    try:
        if isinstance(value, list):
            result.append("[")
            for i, item in enumerate(value):
                if i:
                    result.append(", ")
                encode(item, sort_keys, parents, result)
            result.append("]")
            return

        for key in value:
            if not isinstance(key, str):
                raise TypeError
        keys = sorted(value) if sort_keys else value
        result.append("{")
        for i, key in enumerate(keys):
            if i:
                result.append(", ")
            result.append(dump_string(key))
            result.append(": ")
            encode(value[key], sort_keys, parents, result)
        result.append("}")
    finally:
        parents.remove(index)


def dumps(value: object) -> str:
    result: list[str] = []
    encode(value, False, set(), result)
    return "".join(result)


def dumps_sorted(value: object) -> str:
    result: list[str] = []
    encode(value, True, set(), result)
    return "".join(result)
