from tapify import test

from splin.formatter import FileEvent
from splin.formatters.stream import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))


@test('stream: report prints the places of a file')
def _(t):
    event = FileEvent('a.py', '', [PLACE], 0, 1, 1, 1)
    result = create_formatter().report(event)
    summary = '✖ 1 error in 1 file\n  fixable with the `--fix` option\n'
    expected = f'a.py\n 2:3  error   bad  p/r \n\n{summary}'
    t.equal(result, expected)
    t.end()


@test('stream: report prints nothing for a file with no place')
def _(t):
    create_formatter().report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.not_ok(create_formatter().report(FileEvent('a.py', '', [], 0, 1, 0, 0)))
    t.end()
