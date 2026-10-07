from collections.abc import Sequence
from itertools import combinations, combinations_with_replacement, permutations, product


def menus(soups: Sequence[str], mains: Sequence[str]) -> list[tuple[str, str]]:
    return list(product(soups, mains))


def codes(alphabet: str, length: int) -> list[str]:
    if length < 0:
        raise ValueError
    return list(map(lambda x: "".join(x), product(alphabet, repeat=length)))


def photos(people: Sequence[str]) -> list[tuple[str, ...]]:
    return list(permutations(people))


def teams(people: Sequence[str], size: int) -> list[tuple[str, ...]]:
    if size < 0:
        raise ValueError
    return list(combinations(people, r=size))


def scoops(flavours: Sequence[str], count: int) -> list[tuple[str, ...]]:
    if count < 0:
        raise ValueError
    return list(combinations_with_replacement(flavours, r=count))
