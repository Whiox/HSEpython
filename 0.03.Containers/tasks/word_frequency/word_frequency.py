def word_frequency(text: str) -> dict[str, int]:
    text = text.lower()
    words: list[str] = text.split()

    count: dict[str, int] = {}

    for word in words:
        word = word.strip(""".,!?;:()"' """)
        if not word:
            continue
        if word not in count.keys():
            count[word] = 0
        count[word] += 1

    return count
