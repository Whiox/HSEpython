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

    def __enter__(self) -> dict[str, Any]:
        self.committed: bool = False
        self.error: BaseException | None = None

        self._target = self.target.copy()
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
        self.target.update(self._target)

        return isinstance(excinst, self.suppress)
