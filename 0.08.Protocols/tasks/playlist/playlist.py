from typing import Any


class Playlist:
    def __init__(self, tracks: list[str]) -> None:
        self.tracks: list[str] = tracks.copy()

    def __len__(self) -> int:
        return len(self.tracks)

    def __getitem__(self, index: Any) -> Any:
        if isinstance(index, slice):
            return Playlist(self.tracks[index])
        if isinstance(index, int):
            return self.tracks[index]
        raise ValueError

    def __repr__(self) -> str:
        return f"Playlist({self.tracks!r})"

    @staticmethod
    def can_iterate(value: Any) -> bool:
        try:
            iter(value)
            return True

        except TypeError:
            return False
