import dataclasses
import json

lazy from splin.formatter import FileEvent


class JsonFormatter:
    def __init__(self):
        self.files = []

    def report(self, event: FileEvent):
        if event.places:
            places = [dataclasses.asdict(place) for place in event.places]
            self.files.append({'name': event.name, 'places': places})
        if event.index + 1 < event.count:
            return None
        return json.dumps(self.files) + '\n'


def create_formatter(**_):
    return JsonFormatter()
