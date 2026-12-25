from splin.formatters.dump import create_formatter as create_dump
lazy from splin.formatter import FileEvent


def _percent(done, count):
    return (done * 200 + count) // (count * 2)


class ProgressFormatter:
    def __init__(self, formatter):
        self.formatter = formatter
        self.texts = []

    def report(self, event: FileEvent):
        mark = f'\r{_percent(event.index + 1, event.count)}%'
        text = self.formatter.report(event)
        if text:
            self.texts.append(text)
        if event.index + 1 < event.count:
            return mark
        return f'{mark}\r{self.stop() or ""}'

    def stop(self):
        texts, self.texts = self.texts, []
        return ''.join(texts) or None


def create_formatter(colors=False, **_):
    return ProgressFormatter(create_dump(colors))
