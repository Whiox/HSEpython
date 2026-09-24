from types import TracebackType
from typing import Any


class Rollback:
    def __init__(
        self,
        target: dict[str, Any],
        suppress: tuple[type[BaseException], ...] = (),
    ) -> None:
        self.target = target
        self.suppress = suppress

        self.committed: bool = False
        self.error: BaseException | None = None
        self.snapshots: list[dict[str, Any]] = []

    def __enter__(self) -> dict[str, Any]:
        self.committed = False
        self.error = None

        self.snapshots.append(self.target.copy())
        return self.target

    def __exit__(
        self,
        exctype: type[BaseException] | None,
        excinst: BaseException | None,
        exctb: TracebackType | None,
    ) -> bool:
        snapshot = self.snapshots.pop()

        if exctype is None:
            self.committed = True
            self.error = None
            return False

        self.committed = False
        self.error = excinst

        self.target.clear()
        self.target.update(snapshot)

        return issubclass(exctype, self.suppress)

