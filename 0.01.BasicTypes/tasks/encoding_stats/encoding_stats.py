def encoding_stats(text: str) -> tuple[int, int, int, bool]:
    return (
        len(text),
        len(text.encode("utf-8")),
        len(text.encode("utf-16le")),
        len(text.encode("utf-8")) == len(text),
    )
