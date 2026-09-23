import io
import sys
from types import TracebackType


class Captured:
    def __init__(self) -> None:
        self.text = ""
        self.lines: list[str] = []

    def __enter__(self) -> Captured:
        self.buffer = io.StringIO()
        self.stdout = sys.stdout

        sys.stdout = self.buffer

        return self

    def __exit__(
        self,
        exctype: type[BaseException] | None,
        excinst: BaseException | None,
        exctb: TracebackType | None,
    ) -> None:
        self.text = self.buffer.getvalue()
        self.lines = self.text.splitlines()

        sys.stdout = self.stdout
