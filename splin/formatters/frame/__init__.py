from splin.formatters.codeframe import frame
from splin.formatters.dump import summary
lazy from splin.formatter import FileEvent


class FrameFormatter:
    def __init__(self, colors=False):
        self.colors = colors

    def report(self, event: FileEvent):
        return frame(event) + summary(event, self.colors) or None


def create_formatter(colors=False, **_):
    return FrameFormatter(colors)
