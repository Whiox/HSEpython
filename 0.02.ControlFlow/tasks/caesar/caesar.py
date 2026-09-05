import string


def caesar(text: str, shift: int) -> str:
    encoded = ""

    for letter in text:
        if letter in string.ascii_letters:
            if letter.islower():
                encoded += chr((ord(letter) - ord("a") + shift) % 26 + ord("a"))
            else:
                encoded += chr((ord(letter) - ord("A") + shift) % 26 + ord("A"))
        elif letter not in (string.punctuation + " " + string.digits):
            if letter == "ё":
                encoded += letter
                continue
            if letter.islower():
                encoded += chr((ord(letter) - ord("а") + shift) % 32 + ord("а"))
            else:
                encoded += chr((ord(letter) - ord("А") + shift) % 32 + ord("А"))
        else:
            encoded += letter

    return encoded
