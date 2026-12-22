from tapify import test

from splin.formatter import FileEvent
from splin.formatters.dump import create_formatter, summary
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))


@test('dump: report prints the places of a file')
def _(t):
    event = FileEvent('a.py', '', [PLACE], 0, 2, 1, 1)
    result = create_formatter().report(event)
    expected = 'a.py\n  2:3  error   bad  p/r\n\n'
    t.equal(result, expected)
    t.end()


@test('dump: report prints the summary on the last file')
def _(t):
    event = FileEvent('a.py', '', [], 1, 2, 1, 1)
    result = create_formatter().report(event)
    expected = '✖ 1 error in 1 file\n  fixable with the `--fix` option\n'
    t.equal(result, expected)
    t.end()


@test('dump: report prints nothing when all is clean')
def _(t):
    create_formatter().report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.not_ok(create_formatter().report(FileEvent('a.py', '', [], 0, 1, 0, 0)))
    t.end()


@test('dump: summary is empty before the last file')
def _(t):
    summary(FileEvent('a.py', '', [], 0, 2, 1, 1))
    t.not_ok(summary(FileEvent('a.py', '', [], 0, 2, 1, 1)))
    t.end()


@test('dump: report uses the plural for many errors and files')
def _(t):
    event = FileEvent('a.py', '', [], 1, 2, 2, 3)
    t.match(create_formatter().report(event), r'✖ 3 errors in 2 files')
    t.end()


@test('dump: report aligns the columns of many places')
def _(t):
    places = [Place('p/r', 'bad', Position(2, 3)), Place('p/s', 'worse', Position(10, 4))]
    event = FileEvent('a.py', '', places, 0, 2, 1, 2)
    result = create_formatter().report(event)
    expected = 'a.py\n  2:3   error   bad    p/r\n  10:4  error   worse  p/s\n\n'
    t.equal(
        result,
        expected,
    )
    t.end()


@test('dump: report uses color when it is on')
def _(t):
    event = FileEvent('a.py', '', [PLACE], 0, 1, 1, 1)
    t.match(create_formatter(colors=True).report(event), '\x1b\\[4ma.py\x1b\\[0m')
    t.end()


@test('dump: report uses no color by default')
def _(t):
    event = FileEvent('a.py', '', [PLACE], 0, 1, 1, 1)
    t.not_match(create_formatter().report(event), '\x1b')
    t.end()
