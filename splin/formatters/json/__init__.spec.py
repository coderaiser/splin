import json

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.json import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('json: report returns nothing before the last file')
def _(t):
    create_formatter().report(FIRST)
    t.not_ok(create_formatter().report(FIRST))
    t.end()


@test('json: report returns all errors on the last file')
def _(t):
    formatter = create_formatter()
    formatter.report(FIRST)
    place = {'rule': 'p/r', 'message': 'bad', 'position': {'line': 2, 'column': 3}}
    result = json.loads(formatter.report(LAST))
    error = {'name': 'a.py', 'source': FIRST.source, 'places': [place]}
    expected = {'errors': [error], 'filesCount': 1, 'errorsCount': 1}
    t.deep_equal(result, expected)
    t.end()


@test('json: report returns no errors for a clean run')
def _(t):
    result = json.loads(create_formatter().report(CLEAN))
    expected = {'errors': [], 'filesCount': 0, 'errorsCount': 0}
    t.deep_equal(result, expected)
    t.end()
