def color(code: str) -> tuple[int, int, int, int, bool]:
    r, g, b = code[-6:-4], code[-4:-2], code[-2:]
    r, g, b = int(r, 16), int(g, 16), int(b, 16)

    brightness = round(0.299 * r + 0.587 * g + 0.114 * b)
    white_text = brightness < 128

    return (
        r,
        g,
        b,
        brightness,
        white_text,
    )
