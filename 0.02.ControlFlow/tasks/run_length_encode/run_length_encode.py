def run_length_encode(text: str) -> str:
    encoded = ""

    last_letter = ""
    count = 1

    for char in text:
        if char != last_letter:
            if last_letter:
                encoded += last_letter
                encoded += str(count)

            last_letter = char
            count = 1

        else:
            count += 1

    if last_letter:
        encoded += last_letter
        encoded += str(count)


    return encoded
