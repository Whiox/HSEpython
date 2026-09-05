def text_wrap(text: str, width: int) -> list[str]:
    result: list[str] = []
    data = text.split()

    current_lenght: int = 0
    current_string: str = ""

    for word in data:
        lenght = len(word)

        if current_lenght + lenght > width - 1:
            if current_string:
                result.append(current_string.strip())
                current_lenght = 0
                current_string = ""

        if current_lenght + lenght <= width - 1:
            current_lenght += lenght
            current_string += f"{word} "

        else:
            result.append(word)
            current_lenght = 0
            current_string = ""

    if current_string:
        result.append(current_string.strip())

    return result

