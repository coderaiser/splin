import re

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.time import create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
CLEAN = FileEvent('a.py', 'x = 1\n', [], 0, 1, 0, 0)
FIRST = FileEvent('a.py', 'x = 1\ny = (\n', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)


@test('time: report prints the dump before the last file')
def _(t):
    t.match(create_formatter().report(FIRST), re.compile(r'^a.py'))
    t.end()


@test('time: report prints the time on the last file')
def _(t):
    t.match(create_formatter().report(CLEAN), re.compile(r'^time: \d+\.\d{3}s\n$'))
    t.end()


@test('time: report returns nothing for a clean file before the last')
def _(t):
    create_formatter().report(FileEvent('a.py', '', [], 0, 2, 0, 0))
    t.not_ok(create_formatter().report(FileEvent('a.py', '', [], 0, 2, 0, 0)))
    t.end()


@test('time: report keeps the start of the first file')
def _(t):
    formatter = create_formatter()
    formatter.report(FileEvent('a.py', '', [], 0, 2, 0, 0))
    t.match(formatter.report(FileEvent('b.py', '', [], 1, 2, 0, 0)), re.compile(r'^time: '))
    t.end()
