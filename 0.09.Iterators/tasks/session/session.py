from collections.abc import Generator, Iterable

# Команда кассе: число — цена блюда, строка — «пересчёт», «оплата» или «сбой».
Command = int | str


def session(log: list[str]) -> Generator[int, int | None]:
    total = 0
    log.append("открыт")

    while True:
        try:
            price = yield total
        except ValueError:
            total = 0
            log.append("пересчёт")
        except GeneratorExit:
            log.append(f"брошен: {total}")
            raise
        except BaseException as error:
            log.append(f"сорван: {error}")
            raise
        else:
            if price is None:
                log.append(f"оплачен: {total}")
                return

            total += price


def run(commands: Iterable[Command], log: list[str]) -> int:
    cash = session(log)

    try:
        total = next(cash)

        for command in commands:
            if isinstance(command, int):
                total = cash.send(command)
            elif command == "пересчёт":
                total = cash.throw(ValueError())
            elif command == "оплата":
                try:
                    cash.send(None)
                except StopIteration:
                    return total
            elif command == "сбой":
                cash.throw(RuntimeError("касса зависла"))

        return total
    finally:
        cash.close()


def totals(prices: Iterable[int], log: list[str]) -> Generator[int]:
    cash = session(log)

    try:
        next(cash)

        for price in prices:
            yield cash.send(price)
    finally:
        cash.close()
