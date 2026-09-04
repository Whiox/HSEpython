def describe_command(line: str) -> str:
    data = line.split()

    if not data:
        return "пустая команда"

    command = data[0]

    if command == "quit" and len(data) == 1:
        return "выход"

    elif command == "move" and len(data) == 3:
        return f"движение в ({data[1]}, {data[2]})"

    elif command == "say":
        return f"сообщение: {' '.join(data[1:])}"

    return "неизвестная команда"
