from collections import deque
from collections.abc import Iterable


def shift(people: Iterable[str], step: int) -> list[str]:
    que: deque[str] = deque(people)
    que.rotate(step)
    return [el for el in que]


def serve(people: Iterable[str], step: int) -> list[str]:
    if step < 1:
        raise ValueError
    result: list[str] = []
    que: deque[str] = deque(people)
    while que:
        que.rotate(-(step - 1))
        result.append(que.popleft())
    return result


def last(events: Iterable[str], size: int) -> deque[str]:
    d: deque[str] = deque(events, maxlen=size)
    return d


def is_palindrome(text: str) -> bool:
    d: deque[str] = deque(char for char in text.lower() if char.isalpha())
    d.reverse()
    return d == deque(char for char in text.lower() if char.isalpha())
