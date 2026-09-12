def chunk(data: bytearray, start: int, size: int) -> memoryview:
    return memoryview(data)[start : size + start]


def copy_chunk(data: bytearray, start: int, size: int) -> bytearray:
    return bytearray(data[start : size + start])


def total(window: memoryview) -> int:
    return sum(window)


def overwrite(window: memoryview, values: list[int]) -> None:
    for index, value in enumerate(values):
        window[index] = value


def is_shared(window: memoryview, data: bytearray) -> bool:
    return window.obj is data
