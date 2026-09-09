def group_by_length(words: list[str]) -> dict[int, list[str]]:
    grouped_words: dict[int, list[str]] = {}

    for word in words:
        if len(word) not in grouped_words.keys():
            grouped_words[len(word)] = []
        grouped_words[len(word)].append(word)

    return grouped_words
