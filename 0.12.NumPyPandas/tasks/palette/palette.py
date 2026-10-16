import numpy as np
import numpy.typing as npt

# Цветная картинка: (высота, ширина, 3) — красный, зелёный и синий канал.
Colour = npt.NDArray[np.uint8]
# Одноканальная картинка: (высота, ширина).
Gray = npt.NDArray[np.uint8]

RED, GREEN, BLUE = 0, 1, 2

# Веса, с которыми глаз видит каналы: зелёный он различает лучше всего.
LUMA = np.array([0.299, 0.587, 0.114])


def check(image: Colour) -> None:
    if image.ndim != 3 or image.shape[2] != 3 or image.dtype != np.uint8:
        raise ValueError


def check_gray(image: Gray) -> None:
    if image.ndim != 2 or image.dtype != np.uint8:
        raise ValueError


def channel(image: Colour, number: int) -> Gray:
    check(image)
    if number not in (0, 1, 2):
        raise ValueError
    return image[..., number]


def swap_red_and_blue(image: Colour) -> Colour:
    check(image)
    return image[..., ::-1]


def from_channels(red: Gray, green: Gray, blue: Gray) -> Colour:
    check_gray(red)
    check_gray(green)
    check_gray(blue)

    if red.shape != green.shape or green.shape != blue.shape:
        raise ValueError
    return np.dstack((red, green, blue))


def to_gray(image: Colour) -> Gray:
    check(image)
    return np.round(np.sum(image * LUMA, axis=2)).astype(np.uint8)


def side_by_side(left: Colour, right: Colour) -> Colour:
    check(left)
    check(right)

    if left.shape[0] != right.shape[0]:
        raise ValueError
    return np.hstack((left, right))


def stacked(top: Colour, bottom: Colour) -> Colour:
    check(top)
    check(bottom)

    if top.shape[1] != bottom.shape[1]:
        raise ValueError
    return np.vstack((top, bottom))
