import numpy as np
import numpy.typing as npt

# Чёрно-белое изображение: двумерная таблица яркостей от 0 до 255.
Image = npt.NDArray[np.uint8]


def check(image: Image) -> None:
    if image.ndim != 2 or image.dtype != np.uint8:
        raise ValueError


def crop(image: Image, top: int, left: int, height: int, width: int) -> Image:
    check(image)

    if top < 0 or left < 0 or height <= 0 or width <= 0:
        raise ValueError
    if top + height > image.shape[0] or left + width > image.shape[1]:
        raise ValueError
    return image[top : top + height, left : left + width]


def flip_left_right(image: Image) -> Image:
    check(image)

    return image[:, ::-1]


def flip_upside_down(image: Image) -> Image:
    check(image)

    return image[::-1, :]


def invert(image: Image) -> Image:
    check(image)

    return np.uint8(255) - image


def brighten(image: Image, amount: int) -> Image:
    check(image)

    amount = max(-255, min(255, amount))
    result = image.astype(np.int16) + amount
    return np.clip(result, 0, 255).astype(np.uint8)


def threshold(image: Image, level: int) -> Image:
    check(image)

    image[image > level] = 255
    image[image <= level] = 0
    return image


def count_dark(image: Image, level: int) -> int:
    check(image)
    return int(np.sum(image < level))
