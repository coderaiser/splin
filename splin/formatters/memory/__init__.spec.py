import io
import os
import re

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.memory import (
    MemoryFormatter,
    create_formatter,
    format_size,
    format_time,
    read_rss,
)
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
FIRST = FileEvent('a.py', '', [PLACE], 0, 2, 1, 1)
LAST = FileEvent('b.py', '', [], 1, 2, 1, 1)
MEGABYTE = 1024 * 1024
USAGE = (lambda: 65 * MEGABYTE, lambda: (10 * MEGABYTE, 20 * MEGABYTE))


def _formatter(stream=None, colors=False, *, heap=True):
    return MemoryFormatter(stream or io.StringIO(), colors=colors, usage=USAGE, heap=heap)


@test('memory: format_size gives bytes')
def _(t):
    result = format_size(12)
    expected = '12b'
    t.equal(result, expected)
    t.end()


@test('memory: format_size gives megabytes with two digits')
def _(t):
    result = format_size(65 * MEGABYTE + 300_000)
    expected = '65.29mb'
    t.equal(result, expected)
    t.end()


@test('memory: format_time pads the minutes and the seconds')
def _(t):
    result = format_time(65)
    expected = '01:05'
    t.equal(result, expected)
    t.end()


@test('memory: report returns nothing before the last file')
def _(t):
    formatter = _formatter()
    result = formatter.report(FIRST)
    formatter.report(LAST)
    t.not_ok(result)
    t.end()


@test('memory: the bar shows the rss')
def _(t):
    stream = io.StringIO()
    _formatter(stream).report(FIRST)
    t.match(stream.getvalue(), r'50% \| 1 \| 1/2 \| 65mb$')
    t.end()


@test('memory: report prints the dump, then the heap, the rss, and the time')
def _(t):
    formatter = _formatter()
    formatter.report(FIRST)
    result = formatter.report(LAST)
    expected = (
        '\ra.py\n  2:3  error   bad  p/r\n\n'
        '✖ 1 error in 1 file\n  fixable with the `--fix` option\n'
        '\nheap used: 10mb\nheap total: 20mb\nrss: 65mb\ntime: 00:00\n\n'
    )
    t.equal(result, expected)
    t.end()


@test('memory: report skips the heap by default')
def _(t):
    result = _formatter(heap=False).report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    expected = '\r\nrss: 65mb\ntime: 00:00\n\n'
    t.equal(result, expected)
    t.end()


@test('memory: create_formatter turns the heap on with the env')
def _(t):
    os.environ['SPLIN_FORMATTER_MEMORY_HEAP'] = '1'
    try:
        formatter = create_formatter(io.StringIO())
        result = formatter.report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    finally:
        os.environ.pop('SPLIN_FORMATTER_MEMORY_HEAP')
    t.match(result, re.compile(r'heap used: [\d.]+(b|kb|mb)\n'))
    t.end()


@test('memory: report prints the info when there is no dump')
def _(t):
    result = _formatter().report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.match(result, re.compile(r'^\r\nheap used: 10mb\n'))
    t.end()


@test('memory: report paints the info')
def _(t):
    formatter = _formatter(colors=True)
    result = formatter.report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.match(result, r'rss: \x1b\[31m65mb\x1b\[0m\n')
    t.end()


@test('memory: create_formatter reads the real memory')
def _(t):
    formatter = create_formatter(io.StringIO())
    result = formatter.report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.match(result, re.compile(r'^\r\nrss: [\d.]+(b|kb|mb|gb)\n'))
    t.end()


@test('memory: read_rss falls back to the peak when there is no statm')
def _(t):
    t.ok(read_rss('/no/such/statm') > 0)
    t.end()


@test('memory: create_formatter hides the bar with SPLIN_PROGRESS_BAR=0')
def _(t):
    stream = io.StringIO()
    os.environ['SPLIN_PROGRESS_BAR'] = '0'
    try:
        create_formatter(stream).report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    finally:
        os.environ.pop('SPLIN_PROGRESS_BAR')
    t.not_ok(stream.getvalue())
    t.end()
