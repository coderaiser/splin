import re

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.frame import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('frame: report shows the frame and the summary on the last file')
def _(t):
    event = FileEvent('a.py', 'x\n', [PLACE], 0, 1, 1, 1)
    t.match(
        create_formatter().report(event),
        re.compile(
            r'^\r100%\ra\.py:2:3\n  1 \| x\n> 2 \|\n    \| \^ bad \(p/r\)\n\n✖ 1 error in 1 file\n'
        ),
    )
    t.end()


@test('frame: report prints the percent for a clean file')
def _(t):
    result = create_formatter().report(CLEAN)
    expected = '\r100%\r'
    t.equal(result, expected)
    t.end()
