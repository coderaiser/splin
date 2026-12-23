from splin.formatters.dump import create_formatter as create_dump
lazy from splin.formatter import FileEvent


class ProgressFormatter:
    def __init__(self, colors=False):
        self.dump = create_dump(colors)
        self.texts = []

    def report(self, event: FileEvent):
        mark = 'x' if event.places else '.'
        text = self.dump.report(event)
        if text:
            self.texts.append(text)
        if event.index + 1 < event.count:
            return mark
        return mark + self.stop()

    def stop(self):
        texts, self.texts = self.texts, []
        return '\n' + ''.join(texts)


def create_formatter(colors=False, **_):
    return ProgressFormatter(colors)
