from splin.formatter import FileEvent, style


def _plural(count, word):
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


def summary(event: FileEvent):
    if event.index + 1 != event.count or not event.errors_count:
        return ""
    errors = _plural(event.errors_count, "error")
    files = _plural(event.files_count, "file")
    return (
        style(f"✖ {errors} in {files}", "bold", "redBright")
        + "\n"
        + style("  fixable with the `--fix` option", "bold", "redBright")
        + "\n"
    )


def _rows(places):
    positions = [f"{place.position.line}:{place.position.column}" for place in places]
    position_width = max(len(position) for position in positions)
    message_width = max(len(place.message) for place in places)
    return [
        f"  {style(position.ljust(position_width), 'gray')}  {style('error', 'red')}   "
        f"{place.message.ljust(message_width)}  {style(place.rule, 'gray')}\n"
        for position, place in zip(positions, places, strict=True)
    ]


class DumpFormatter:
    def report(self, event: FileEvent):
        chunks = []
        if event.places:
            chunks.append(style(event.name, "underline") + "\n")
            chunks += _rows(event.places)
            chunks.append("\n")
        chunks.append(summary(event))
        return "".join(chunks) or None


def create_formatter(**_):
    return DumpFormatter()
