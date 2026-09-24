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
        self.snapshot: dict[str, Any] = {}

    def __enter__(self) -> dict[str, Any]:
        self.committed = False
        self.error = None
        self.snapshot = self.target.copy()
        return self.target

    def __exit__(
        self,
        exctype: type[BaseException] | None,
        excinst: BaseException | None,
        exctb: TracebackType | None,
    ) -> bool:
        if exctype is None:
            self.committed = True
            return False

        self.error = excinst

        self.target.clear()
        self.target.update(self.snapshot)

        return isinstance(excinst, self.suppress)
