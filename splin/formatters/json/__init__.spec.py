import json

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.json import create_formatter
from splin.runner import Place, Position

PLACE = Place("p/r", "bad", Position(2, 3))
CLEAN = FileEvent("a.py", "x = 1\n", [], 0, 1, 0, 0)
FIRST = FileEvent("a.py", "x = 1\ny = (\n", [PLACE], 0, 2, 1, 1)
LAST = FileEvent("b.py", "", [], 1, 2, 1, 1)


@test("json: report returns nothing before the last file")
def _(t):
    t.equal(create_formatter().report(FIRST), None)
    t.end()


@test("json: report returns a list on the last file")
def _(t):
    formatter = create_formatter()
    formatter.report(FIRST)
    place = {"rule": "p/r", "message": "bad", "position": {"line": 2, "column": 3}}
    t.deep_equal(json.loads(formatter.report(LAST)), [{"name": "a.py", "places": [place]}])
    t.end()


@test("json: report returns an empty list for a clean run")
def _(t):
    t.equal(create_formatter().report(CLEAN), "[]\n")
    t.end()
