from splin.formatter import FileEvent


class DumpFormatter:
    def report(self, event: FileEvent):
        chunks = []
        if event.places:
            chunks.append(f"{event.name}\n")
            chunks += [
                f"  {place.position.line}:{place.position.column}  {place.message}  {place.rule}\n"
                for place in event.places
            ]
            chunks.append("\n")
        if event.index + 1 == event.count and event.errors_count:
            chunks.append(f"✖ {event.errors_count} errors in {event.files_count} files\n")
        return "".join(chunks) or None


def create_formatter(**_):
    return DumpFormatter()
