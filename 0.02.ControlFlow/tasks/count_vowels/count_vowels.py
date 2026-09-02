def count_vowels(text: str) -> int:
    return sum([text.lower().count(letter) for letter in "aeiouаеёиоуыэюя"])
