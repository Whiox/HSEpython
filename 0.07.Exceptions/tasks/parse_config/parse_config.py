ConfigValue = bool | int | str


class LineError(Exception):
    def __init__(self, line: int, reason: str) -> None:
        self.line: int = line
        super().__init__(f"строка {line}: {reason}")


class MissingEqualsError(LineError):
    def __init__(self, line: int) -> None:
        super().__init__(line, "нет знака =")


class BadKeyError(LineError):
    def __init__(self, line: int, key: str) -> None:
        self.key = key
        super().__init__(line, f"недопустимый ключ {key!r}")


class BadValueError(LineError):
    def __init__(self, line: int, key: str) -> None:
        self.key = key
        super().__init__(line, f"пустое значение для ключа {key!r}")


class DuplicateKeyError(LineError):
    def __init__(self, line: int, key: str, first_line: int) -> None:
        self.key = key
        self.first_line = first_line
        super().__init__(line, f"ключ {key!r} уже задан в строке {first_line}")


class ConfigError(Exception):
    def __init__(self, errors: list[LineError]) -> None:
        self.errors = errors
        super().__init__(f"ошибок в конфиге: {len(errors)}")


def parse_config(lines: list[str], strict: bool = True) -> dict[str, ConfigValue]:
    result: dict[str, ConfigValue] = {}
    first_lines: dict[str, int] = {}
    errors: list[LineError] = []
    allowed = "abcdefghijklmnopqrstuvwxyz0123456789_"

    for number, line in enumerate(lines, start=1):
        if not line.strip() or line.strip().startswith("#"):
            continue

        if "=" not in line:
            errors.append(MissingEqualsError(number))
            continue

        key, value = map(str.strip, line.split("=", 1))

        if not key or key[0].isdigit() or any(ch not in allowed for ch in key):
            errors.append(BadKeyError(number, key))
            continue

        if key in result:
            errors.append(DuplicateKeyError(number, key, first_lines[key]))
            continue

        if not value:
            errors.append(BadValueError(number, key))
            continue

        parsed: ConfigValue

        if value == "false":
            parsed = False
        elif value == "true":
            parsed = True
        else:
            try:
                parsed = int(value)
            except ValueError:
                parsed = value

        result[key] = parsed
        first_lines[key] = number

    if strict and errors:
        raise ConfigError(errors) from errors[0]

    return result


def check_config(lines: list[str]) -> list[LineError]:
    try:
        parse_config(lines)
    except ConfigError as error:
        return error.errors

    return []
