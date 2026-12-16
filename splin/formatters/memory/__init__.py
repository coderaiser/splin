import sys

from splin.formatter import FileEvent
from splin.formatters.dump import create_formatter as create_dump


class MemoryFormatter:
    def __init__(self, colors=False):
        self.dump = create_dump(colors)

    def report(self, event: FileEvent):
        text = self.dump.report(event) or ""
        if event.index + 1 == event.count:
            text += f"memory: {sys.getallocatedblocks()} blocks\n"
        return text or None


def create_formatter(colors=False, **_):
    return MemoryFormatter(colors)
