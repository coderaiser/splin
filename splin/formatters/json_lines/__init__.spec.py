import re

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.json_lines import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('json_lines: report returns a line for a file with places')
def _(t):
    t.match(create_formatter().report(FIRST), re.compile(r'^\{"name":"a.py","places":\['))
    t.end()


@test('json_lines: report returns a line for a clean file')
def _(t):
    result = create_formatter().report(CLEAN)
    expected = '{"name":"a.py","places":[],"index":0,"count":1,"filesCount":0,"errorsCount":0}\n'
    t.equal(result, expected)
    t.end()
