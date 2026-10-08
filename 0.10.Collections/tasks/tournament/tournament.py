from collections.abc import Iterable, Sequence
from itertools import combinations
from typing import NamedTuple


class Match(NamedTuple):
    """Сыгранный матч. winner is None — ничья."""

    left: str
    right: str
    winner: str | None


def schedule(players: Sequence[str]) -> list[tuple[str, str]]:
    return list(combinations(players, r=2))


def missing(players: Sequence[str], played: Iterable[Match]) -> list[tuple[str, str]]:
    known = set(players)
    done: set[frozenset[str]] = set()

    for player in played:
        if not (
            {player.left, player.right} <= known
            or player.winner not in (None, player.left, player.right)
        ):
            raise ValueError
        done.add(frozenset((player.left, player.right)))

    return [pair for pair in schedule(players) if frozenset(pair) not in done]


def standings(players: Sequence[str], played: Iterable[Match]) -> dict[str, int]:
    points = dict.fromkeys(players, 0)

    for game in played:
        if not {game.left, game.right} <= points.keys() or game.winner not in (
            None,
            game.left,
            game.right,
        ):
            raise ValueError

        recipients = (game.left, game.right) if game.winner is None else (game.winner,)
        for player in recipients:
            points[player] += 1 if game.winner is None else 3

    return points


def podium(players: Sequence[str], played: Iterable[Match], count: int) -> list[tuple[str, int]]:
    if count < 0:
        raise ValueError
    return sorted(standings(players, played).items(), key=lambda x: (-x[1], x[0]))[:count]
