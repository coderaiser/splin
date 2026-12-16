from splin.formatter import FileEvent
from splin.formatters.dump import create_formatter as create_dump


class ProgressFormatter:
    def __init__(self):
        self.dump = create_dump()
        self.texts = []

    def report(self, event: FileEvent):
        mark = "x" if event.places else "."
        text = self.dump.report(event)
        if text:
            self.texts.append(text)
        if event.index + 1 < event.count:
            return mark
        return mark + "\n" + "".join(self.texts)


def create_formatter(**_):
    return ProgressFormatter()
