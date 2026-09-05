import string


def caesar(text: str, shift: int) -> str:
    alphabets = (
        string.ascii_lowercase,
        string.ascii_uppercase,
        "абвгдежзийклмнопрстуфхцчшщъыьэюя",
        "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ",
    )
    encoded = ""

    for letter in text:
        for alphabet in alphabets:
            if letter in alphabet:
                encoded += chr(
                    (ord(letter) - ord(alphabet[0]) + len(alphabet) + shift) % len(alphabet)
                    + ord(alphabet[0])
                )
                break
        else:
            encoded += letter

    return encoded
