def count_vowels(text: str) -> int:
    return sum([text.lower().count(l) for l in "aeiouаеёиоуыэюя"])
