from tapify import test

from splin.formatter import FileEvent
from splin.formatters.codeframe import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('codeframe: report shows the line and a caret')
def _(t):
    result = create_formatter().report(FIRST)
    expected = 'a.py:2:3\n  1 | x = 1\n> 2 | y = (\n    |    ^ bad (p/r)\n  3 |\n\n'
    t.equal(
        result,
        expected,
    )
    t.end()


@test('codeframe: report shows an empty line for a line out of range')
def _(t):
    event = FileEvent('a.py', '', [Place('system', 'bad', Position(1, 1))], 0, 1, 1, 1)
    t.match(create_formatter().report(event), r'> 1 \|\n    \| \^ bad')
    t.end()


@test('codeframe: report returns nothing for a clean file')
def _(t):
    create_formatter().report(CLEAN)
    t.not_ok(create_formatter().report(CLEAN))
    t.end()
