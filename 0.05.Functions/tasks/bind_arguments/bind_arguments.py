from typing import Any


def bind_arguments(
    parameters: list[tuple[str, str]],
    defaults: dict[str, Any],
    args: list[Any],
    kwargs: dict[str, Any],
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    for name, arg_type in parameters:
        if arg_type == "p":
            if args:
                params[name] = args.pop(0)
            else:
                params[name] = defaults[name]
        elif arg_type == "n":
            if name in kwargs.keys():
                params[name] = kwargs[name]
            else:
                if args:
                    params[name] = args.pop(0)
                else:
                    params[name] = defaults[name]
        else:
            if name in kwargs.keys():
                params[name] = kwargs[name]
            else:
                params[name] = defaults[name]

    return params
