from typing import Any, Callable  # noqa: UP035  — в лекции показан именно typing.Callable


class RetryError(Exception):
    def __init__(self, attempts: int, last_error: BaseException) -> None:
        self.attempts = attempts
        self.last_error = last_error

        super().__init__(f"попытки исчерпаны: {attempts}")


def retry(
    action: Callable[[], Any],
    attempts: int = 3,
    retry_on: tuple[type[BaseException], ...] = (Exception,),
) -> Any:
    if attempts <= 1:
        raise ValueError("число попыток должно быть положительным")

    for attempt in range(attempts):
        try:
            return action()

        except retry_on as error:
            if attempt + 1 == attempts:
                raise RetryError(attempts=attempt + 1, last_error=error) from error
