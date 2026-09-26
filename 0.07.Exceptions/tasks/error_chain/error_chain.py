def error_chain(error: BaseException) -> list[BaseException]:
    chain: list[BaseException] = [error]

    while error.__cause__ or error.__context__:
        if error.__cause__:
            chain.append(error.__cause__)
            error = error.__cause__
        elif not error.__suppress_context__ and error.__context__:
            chain.append(error.__context__)
            error = error.__context__
        else:
            break

    return chain


def root_cause(error: BaseException) -> BaseException:
    return error_chain(error)[-1]


def explain(error: BaseException) -> str:
    lines: list[str] = []
    visited: set[int] = set()
    depth = 0

    current: BaseException = error
    prefix = ""

    while id(current) not in visited:
        visited.add(id(current))

        lines.append(f"{' ' * depth}{prefix}{current.__class__.__name__}: {current}")

        if current.__cause__:
            current = current.__cause__
            prefix = "причина: "
        elif not current.__suppress_context__ and current.__context__:
            current = current.__context__
            prefix = "в процессе: "
        else:
            break

        depth += 2

    return "\n".join(lines)
