lazy from splin.formatter import FileEvent


def frame(event: FileEvent):
    lines = event.source.splitlines()
    chunks = []
    for place in event.places:
        line, column = place.position.line, place.position.column
        text = lines[line - 1] if line <= len(lines) else ''
        margin = ' ' * len(str(line))
        chunks.append(f'{event.name}:{line}:{column} {place.message} ({place.rule})\n')
        chunks.append(f'  {line} | {text}\n')
        chunks.append(f'  {margin} | {" " * column}^\n\n')
    return ''.join(chunks)


class CodeFrameFormatter:
    def report(self, event: FileEvent):
        return frame(event) or None


def create_formatter(**_):
    return CodeFrameFormatter()
