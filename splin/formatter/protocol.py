from typing import Protocol

from splin.formatter.event import FileEvent


class Formatter(Protocol):
    def report(self, event: FileEvent) -> str | None: ...
