import time

from splin.formatters.dump import create_formatter as create_dump
lazy from splin.formatter import FileEvent


class TimeFormatter:
    def __init__(self, colors=False):
        self.dump = create_dump(colors)
        self.start = None

    def report(self, event: FileEvent):
        if self.start is None:
            self.start = time.perf_counter()
        text = self.dump.report(event) or ''
        if event.index + 1 == event.count:
            text += f'time: {time.perf_counter() - self.start:.3f}s\n'
        return text or None


def create_formatter(colors=False, **_):
    return TimeFormatter(colors)
