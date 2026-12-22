lazy from splin.formatter import FileEvent


class StreamFormatter:
    def report(self, event: FileEvent):
        lines = [
            f'{event.name}:{place.position.line}:{place.position.column}: '
            f'{place.message} ({place.rule})\n'
            for place in event.places
        ]
        return ''.join(lines) or None


def create_formatter(**_):
    return StreamFormatter()
