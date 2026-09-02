def slice_parts(text: str) -> tuple[str, str, str]:
    return (
        text[::-1],
        text[::2],
        text[-3:]
    )
