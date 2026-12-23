from tapify import test

from splin.formatter import FileEvent
from splin.formatters.progress import create_formatter
from splin.runner import Place, Position

DUMP = 'a.py\n  2:3  error   bad  p/r\n\n✖ 1 error in 1 file\n  fixable with the `--fix` option\n'

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('progress: report marks a file with places')
def _(t):
    result = create_formatter().report(FIRST)
    expected = 'x'
    t.equal(result, expected)
    t.end()


@test('progress: report marks a clean last file and prints the dump')
def _(t):
    formatter = create_formatter()
    formatter.report(FIRST)
    result = formatter.report(LAST)
    t.equal(
        result,
        '.\n' + DUMP,
    )
    t.end()


@test('progress: report prints no dump for a clean run')
def _(t):
    result = create_formatter().report(CLEAN)
    expected = '.\n'
    t.equal(result, expected)
    t.end()


@test('progress: stop gives the errors found before the end')
def _(t):
    formatter = create_formatter()
    formatter.report(FIRST)
    result = formatter.stop()
    expected = '\n' + 'a.py\n  2:3  error   bad  p/r\n\n'
    t.equal(result, expected)
    t.end()
