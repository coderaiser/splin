import io
import os

from splin.formatter import FileEvent
from splin.formatters.dump import create_formatter as create_dump

WIDTH = 20


class ProgressBarFormatter:
    def __init__(self, stream, min_count=0):
        self.stream = stream
        self.min_count = min_count
        self.dump = create_dump()
        self.texts = []

    def _draw(self, event):
        done = (event.index + 1) * WIDTH // event.count
        errors = event.errors_count or "👌"
        bar = "#" * done + "-" * (WIDTH - done)
        self.stream.write(f"\r[{bar}] {event.index + 1}/{event.count} {event.name} {errors}")

    def report(self, event: FileEvent):
        text = self.dump.report(event)
        if event.count <= self.min_count:
            return text
        if text:
            self.texts.append(text)
        self._draw(event)
        if event.index + 1 < event.count:
            return None
        self.stream.write("\n")
        return "\r" + "".join(self.texts) if self.texts else None


def create_formatter(stream, **_):
    if os.environ.get("SPLIN_PROGRESS_BAR") == "0":
        stream = io.StringIO()
    return ProgressBarFormatter(stream)
