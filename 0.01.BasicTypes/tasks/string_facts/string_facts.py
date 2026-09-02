def string_facts(text: str) -> tuple[int, int, str]:
    return (len(text), text.count(" "), text.upper())
