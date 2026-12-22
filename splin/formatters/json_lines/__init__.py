import dataclasses
import json

lazy from splin.formatter import FileEvent


class JsonLinesFormatter:
    def report(self, event: FileEvent):
        if not event.places:
            return None
        places = [dataclasses.asdict(place) for place in event.places]
        return json.dumps({'name': event.name, 'places': places}) + '\n'


def create_formatter(**_):
    return JsonLinesFormatter()
