def color(code: str) -> tuple[int, int, int, int, bool]:
    red = int(code[-6:-4], 16)
    green = int(code[-4:-2], 16)
    blue = int(code[-2:], 16)

    brightness = round(0.299 * red + 0.587 * green + 0.114 * blue)
    white_text = brightness < 128

    return (
        red,
        green,
        blue,
        brightness,
        white_text,
    )
