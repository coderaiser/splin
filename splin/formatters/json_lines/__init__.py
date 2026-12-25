import dataclasses
import json

lazy from splin.formatter import FileEvent


class JsonLinesFormatter:
    def report(self, event: FileEvent):
        result = {
            'name': event.name,
            'places': [dataclasses.asdict(place) for place in event.places],
            'index': event.index,
            'count': event.count,
            'filesCount': event.files_count,
            'errorsCount': event.errors_count,
        }
        return json.dumps(result, separators=(',', ':'), ensure_ascii=False) + '\n'


def create_formatter(**_):
    return JsonLinesFormatter()
