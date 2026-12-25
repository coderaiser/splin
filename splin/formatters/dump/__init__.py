from splin.formatter import FileEvent, style


def _plural(count, word):
    return f'{count} {word}' if count == 1 else f'{count} {word}s'


def summary(event: FileEvent, colors=False):
    if event.index + 1 != event.count or not event.errors_count:
        return ''
    errors = _plural(event.errors_count, 'error')
    files = _plural(event.files_count, 'file')
    return (
        style(f'✖ {errors} in {files}', 'bold', 'redBright', enabled=colors)
        + '\n'
        + style('  fixable with the `--fix` option', 'bold', 'redBright', enabled=colors)
        + '\n'
    )


def _rows(places, colors):
    positions = [f'{place.position.line}:{place.position.column}' for place in places]
    position_width = max(len(position) for position in positions)
    message_width = max(len(place.message) for place in places)
    rule_width = max(len(place.rule) for place in places)
    return [
        f' {style(position.ljust(position_width), "gray", enabled=colors)}  '
        f'{style("error", "red", enabled=colors)}   '
        f'{place.message.ljust(message_width)}  '
        f'{style(place.rule.ljust(rule_width), "gray", enabled=colors)} \n'
        for position, place in zip(positions, places, strict=True)
    ]


class DumpFormatter:
    def __init__(self, colors=False):
        self.colors = colors

    def report(self, event: FileEvent):
        chunks = []
        if event.places:
            chunks.append(style(event.name, 'underline', enabled=self.colors) + '\n')
            chunks += _rows(event.places, self.colors)
            chunks.append('\n')
        chunks.append(summary(event, self.colors))
        return ''.join(chunks) or None


def create_formatter(colors=False, **_):
    return DumpFormatter(colors)
