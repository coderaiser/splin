from splin.formatter import FileEvent
from splin.formatters.codeframe import frame
from splin.formatters.dump import summary


class FrameFormatter:
    def report(self, event: FileEvent):
        return frame(event) + summary(event) or None


def create_formatter(**_):
    return FrameFormatter()
