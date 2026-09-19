from enum import Enum


# Перечисление готово, менять его не нужно — только пользоваться.
class ErrorKind(Enum):
    FATAL = "fatal"
    LOOKUP = "lookup"
    ARITHMETIC = "arithmetic"
    OS = "os"
    VALUE = "value"
    TYPE = "type"
    OTHER = "other"


def error_kind(error: BaseException) -> ErrorKind:
    if not isinstance(error, Exception):
        return ErrorKind.FATAL
    if isinstance(error, LookupError):
        return ErrorKind.LOOKUP
    if isinstance(error, ArithmeticError):
        return ErrorKind.ARITHMETIC
    if isinstance(error, OSError):
        return ErrorKind.OS
    if isinstance(error, ValueError):
        return ErrorKind.VALUE
    if isinstance(error, TypeError):
        return ErrorKind.TYPE
    return ErrorKind.OTHER


def is_retryable(error: BaseException) -> bool:
    if isinstance(error, ConnectionError) or isinstance(error, TimeoutError):
        return True
    return False


def error_summary(errors: list[BaseException]) -> dict[ErrorKind, int]:
    summary: dict[ErrorKind, int] = {}

    for error in errors:
        kind = error_kind(error)

        if kind not in summary:
            summary[kind] = 0
        summary[kind] += 1

    return summary
