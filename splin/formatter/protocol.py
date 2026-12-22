from typing import Protocol

lazy from splin.formatter.event import FileEvent


class Formatter(Protocol):
    def report(self, event: FileEvent) -> str | None: ...
