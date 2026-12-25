import dataclasses
import json

lazy from splin.formatter import FileEvent


class JsonFormatter:
    def __init__(self):
        self.errors = []

    def report(self, event: FileEvent):
        if event.places:
            places = [dataclasses.asdict(place) for place in event.places]
            self.errors.append({'name': event.name, 'source': event.source, 'places': places})
        if event.index + 1 < event.count:
            return None
        result = {
            'errors': self.errors,
            'filesCount': event.files_count,
            'errorsCount': event.errors_count,
        }
        return json.dumps(result, indent=4, ensure_ascii=False) + '\n'


def create_formatter(**_):
    return JsonFormatter()
