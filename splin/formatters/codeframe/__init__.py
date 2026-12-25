from splin.formatter import style
from splin.formatters.dump import summary
lazy from splin.formatter import FileEvent

LINES_ABOVE = 2
LINES_BELOW = 3


def _code(source, position, message):
    lines = source.split('\n')
    start = max(position.line - LINES_ABOVE - 1, 0)
    end = min(len(lines), position.line + LINES_BELOW)
    width = len(str(end))
    result = []
    for number, text in enumerate(lines[start:end], start + 1):
        mark = '>' if number == position.line else ' '
        line = f'{mark} {number:>{width}} |'
        result.append(f'{line} {text}' if text else line)
        if number == position.line:
            spacing = ''.join(char if char == '\t' else ' ' for char in text[: position.column])
            result.append(f'  {" " * width} | {spacing}^ {message}')
    return '\n'.join(result)


def frame(event: FileEvent, colors=False):
    chunks = []
    for place in event.places:
        position = place.position
        rule = style(f'({place.rule})', 'gray', enabled=colors)
        code = _code(event.source, position, f'{place.message} {rule}')
        chunks.append(f'{event.name}:{position.line}:{position.column}\n{code}\n\n')
    return ''.join(chunks)


class CodeFrameFormatter:
    def __init__(self, colors=False):
        self.colors = colors

    def report(self, event: FileEvent):
        return frame(event, self.colors) + summary(event, self.colors) or None


def create_formatter(colors=False, **_):
    return CodeFrameFormatter(colors)
