from collections import defaultdict
from collections.abc import Iterable, Mapping
from typing import Any


def by_club(pairs: Iterable[tuple[str, str]]) -> defaultdict[str, list[str]]:
    grouped: defaultdict[str, list[str]] = defaultdict(list)

    for name, club in pairs:
        grouped[club].append(name)

    return grouped


def tally(items: Iterable[str]) -> defaultdict[str, int]:
    count: defaultdict[str, int] = defaultdict(int)

    for item in items:
        count[item] += 1

    return count


def known(mapping: Mapping[str, Any], key: str) -> bool:
    return key in mapping


def plain(mapping: Mapping[str, Any]) -> dict[str, Any]:
    return dict(mapping)
