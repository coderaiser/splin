import io
import os
from pathlib import Path
from unittest import mock

from tapify import test

from splin.formatter import FileEvent
from splin.formatters.progress_bar import ProgressBarFormatter, create_formatter
from splin.runner import Place, Position

PLACE = Place('p/r', 'bad', Position(2, 3))
DUMP = 'a.py\n 2:3  error   bad  p/r \n\n✖ 1 error in 1 file\n  fixable with the `--fix` option\n'


class Tty(io.StringIO):
    def isatty(self):
        return True


def _events():
    return [
        FileEvent('a.py', '', [PLACE], 0, 2, 1, 1),
        FileEvent('b.py', '', [], 1, 2, 1, 1),
    ]


def _run(formatter):
    return [formatter.report(event) for event in _events()]


@test('progress_bar: report returns nothing before the last file')
def _(t):
    t.not_ok(_run(ProgressBarFormatter(io.StringIO()))[0])
    t.end()


@test('progress_bar: report returns the dump on the last file')
def _(t):
    result = _run(ProgressBarFormatter(io.StringIO()))[1]
    t.equal(result, '\r' + DUMP)
    t.end()


@test('progress_bar: report redraws the bar for each file')
def _(t):
    stream = io.StringIO()
    _run(ProgressBarFormatter(stream))
    result = stream.getvalue().count('\r')
    t.equal(result, 2)
    t.end()


@test('progress_bar: the bar shows the percent, the errors, the count, and the name')
def _(t):
    stream = io.StringIO()
    ProgressBarFormatter(stream).report(_events()[0])
    t.match(stream.getvalue(), r'50% \| 1 \| 1/2 \| a\.py$')
    t.end()


@test('progress_bar: the bar shows a mark for no errors')
def _(t):
    stream = io.StringIO()
    ProgressBarFormatter(stream).report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.match(stream.getvalue(), '👌')
    t.end()


def _bar_size(name, index=0, count=1, columns=100):
    stream = io.StringIO()
    event = FileEvent(name, '', [], index, count, 0, 0)
    ProgressBarFormatter(stream, columns=columns).report(event)
    return len(stream.getvalue().lstrip('\r').split(' ')[0])


@test('progress_bar: the bar has a fixed size')
def _(t):
    result = _bar_size('a.py')
    t.equal(result, 40)
    t.end()


@test('progress_bar: the bar keeps its size when the name changes')
def _(t):
    expected = _bar_size('a.py')
    result = _bar_size('a' * 200)
    t.equal(result, expected)
    t.end()


@test('progress_bar: the bar keeps its size when the progress changes')
def _(t):
    expected = _bar_size('a.py', 0, 200)
    result = _bar_size('a.py', 199, 200)
    t.equal(result, expected)
    t.end()


@test('progress_bar: the bar gets smaller in a narrow terminal')
def _(t):
    result = _bar_size('a.py', columns=50)
    t.ok(result < 40)
    t.end()


@test('progress_bar: the line fits in a narrow terminal')
def _(t):
    stream = io.StringIO()
    event = FileEvent('a.py', '', [], 0, 1, 0, 0)
    ProgressBarFormatter(stream, columns=30).report(event)
    result = len(stream.getvalue().lstrip('\r').replace('👌', '  '))
    t.ok(result < 30)
    t.end()


@test('progress_bar: the bar cuts a long name')
def _(t):
    stream = io.StringIO()
    event = FileEvent('a' * 200, '', [], 0, 1, 0, 0)
    ProgressBarFormatter(stream, columns=60).report(event)
    t.match(stream.getvalue(), '…$')
    t.end()


@test('progress_bar: the bar cuts to nothing in a narrow terminal')
def _(t):
    stream = io.StringIO()
    event = FileEvent('a' * 20, '', [], 0, 1, 0, 0)
    ProgressBarFormatter(stream, columns=10).report(event)
    t.match(stream.getvalue(), r'\| $')
    t.end()


@test('progress_bar: the bar shows the name relative to the directory')
def _(t):
    stream = io.StringIO()
    event = FileEvent(f'{Path.cwd()}{os.sep}a.py', '', [], 0, 1, 0, 0)
    ProgressBarFormatter(stream).report(event)
    t.match(stream.getvalue(), r'\| a\.py$')
    t.end()


@test('progress_bar: a terminal gets color')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream).report(_events()[0])
    t.match(stream.getvalue(), r'\x1b\[38;2;111;189;241m')
    t.end()


@test('progress_bar: a named color works')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream, 'red').report(_events()[0])
    t.match(stream.getvalue(), r'\x1b\[31m█')
    t.end()


@test('progress_bar: an unknown color gives no color')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream, 'nope').report(_events()[0])
    t.match(stream.getvalue(), r'\x1b\[39m█')
    t.end()


@test('progress_bar: the count of errors is red on a terminal')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream).report(_events()[0])
    t.match(stream.getvalue(), r'\x1b\[31m1\x1b\[0m')
    t.end()


@test('progress_bar: a terminal gets no color without errors')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream).report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.match(stream.getvalue(), '👌')
    t.end()


@test('progress_bar: the bar hides the cursor on a terminal')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream).report(_events()[0])
    t.ok(stream.getvalue().startswith('\x1b[?25l\x1b[?7l'))
    t.end()


@test('progress_bar: the bar hides the cursor one time')
def _(t):
    stream = Tty()
    _run(ProgressBarFormatter(stream))
    result = stream.getvalue().count('\x1b[?25l\x1b[?7l')
    t.equal(result, 1)
    t.end()


@test('progress_bar: the bar clears the line and shows the cursor at the end')
def _(t):
    stream = Tty()
    _run(ProgressBarFormatter(stream))
    t.ok(stream.getvalue().endswith('\r\x1b[2K\x1b[?7h\x1b[?25h'))
    t.end()


@test('progress_bar: a plain stream gets no escape codes')
def _(t):
    stream = io.StringIO()
    _run(ProgressBarFormatter(stream))
    t.not_match(stream.getvalue(), '\x1b')
    t.end()


@test('progress_bar: a clean run returns nothing')
def _(t):
    ProgressBarFormatter(io.StringIO()).report(FileEvent('a.py', '', [], 0, 1, 0, 0))
    t.not_ok(ProgressBarFormatter(io.StringIO()).report(FileEvent('a.py', '', [], 0, 1, 0, 0)))
    t.end()


@test('progress_bar: report skips the bar when the count is not more than min_count')
def _(t):
    stream = io.StringIO()
    ProgressBarFormatter(stream, min_count=5).report(FileEvent('a.py', '', [PLACE], 0, 1, 1, 1))
    stream.getvalue()
    t.not_ok(stream.getvalue())
    t.end()


@test('progress_bar: report returns the dump when the bar is skipped')
def _(t):
    formatter = ProgressBarFormatter(io.StringIO(), min_count=5)
    t.match(formatter.report(FileEvent('a.py', '', [PLACE], 0, 1, 1, 1)), 'a.py')
    t.end()


@test('progress_bar: SPLIN_PROGRESS_BAR=0 turns the bar off')
def _(t):
    stream = io.StringIO()
    os.environ['SPLIN_PROGRESS_BAR'] = '0'
    try:
        _run(create_formatter(stream=stream))
    finally:
        os.environ.pop('SPLIN_PROGRESS_BAR')
    stream.getvalue()
    t.not_ok(stream.getvalue())
    t.end()


@test('progress_bar: SPLIN_PROGRESS_BAR_COLOR sets the color')
def _(t):
    stream = Tty()
    os.environ['SPLIN_PROGRESS_BAR_COLOR'] = 'green'
    try:
        _many(create_formatter(stream=stream))
    finally:
        os.environ.pop('SPLIN_PROGRESS_BAR_COLOR')
    t.match(stream.getvalue(), r'\x1b\[32m█')
    t.end()


def _many(formatter):
    return [formatter.report(FileEvent('a.py', '', [], index, 11, 0, 0)) for index in range(11)]


@test('progress_bar: create_formatter draws on a terminal')
def _(t):
    stream = Tty()
    os.environ.pop('SPLIN_PROGRESS_BAR', None)
    _many(create_formatter(stream=stream))
    t.match(stream.getvalue(), '100%')
    t.end()


@test('progress_bar: create_formatter draws nothing out of a terminal')
def _(t):
    stream = io.StringIO()
    os.environ.pop('SPLIN_PROGRESS_BAR', None)
    _many(create_formatter(stream=stream))
    result = stream.getvalue()
    expected = ''
    t.equal(result, expected)
    t.end()


@test('progress_bar: create_formatter skips the bar for ten files')
def _(t):
    stream = Tty()
    formatter = create_formatter(stream=stream)
    formatter.report(FileEvent('a.py', '', [], 0, 10, 0, 0))
    result = stream.getvalue()
    expected = ''
    t.equal(result, expected)
    t.end()


@test('progress_bar: a redraw erases the rest of the line in a tty')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream, columns=80).report(_events()[0])
    t.match(stream.getvalue(), r'a\.py\x1b\[K$')
    t.end()


@test('progress_bar: a redraw has no escape code out of a tty')
def _(t):
    stream = io.StringIO()
    ProgressBarFormatter(stream).report(_events()[0])
    t.not_match(stream.getvalue(), r'\x1b')
    t.end()


@test('progress_bar: the width comes from the columns argument')
def _(t):
    stream = io.StringIO()
    event = FileEvent('a.py', '', [], 0, 1, 0, 0)
    ProgressBarFormatter(stream, columns=30).report(event)
    result = len(stream.getvalue().lstrip('\r').replace('👌', '  '))
    t.ok(result < 30)
    t.end()


@test('progress_bar: the columns argument does not touch the environment')
def _(t):
    expected = dict(os.environ)
    ProgressBarFormatter(io.StringIO(), columns=30).report(_events()[0])
    result = dict(os.environ)
    t.deep_equal(result, expected)
    t.end()


@test('progress_bar: stop erases the bar and shows the cursor in a tty')
def _(t):
    stream = Tty()
    formatter = ProgressBarFormatter(stream)
    formatter.report(_events()[0])
    formatter.stop()
    t.ok(stream.getvalue().endswith('\r\x1b[2K\x1b[?7h\x1b[?25h'))
    t.end()


@test('progress_bar: stop writes nothing before the first file')
def _(t):
    stream = Tty()
    ProgressBarFormatter(stream).stop()
    t.not_ok(stream.getvalue())
    t.end()


@test('progress_bar: stop writes nothing after the last file')
def _(t):
    stream = Tty()
    formatter = ProgressBarFormatter(stream)
    _run(formatter)
    before = stream.getvalue()
    formatter.stop()
    result = stream.getvalue()
    t.equal(result, before)
    t.end()


def _frames(*moments):
    stream = Tty()
    formatter = ProgressBarFormatter(stream, columns=100)
    with mock.patch('splin.formatters.progress_bar.time', **{'monotonic.side_effect': moments}):
        for index in range(len(moments)):
            formatter._draw(f'frame {index};')
    return stream.getvalue()


@test('progress-bar: draws one frame in 100ms')
def _(t):
    result = _frames(1.0, 1.01, 1.05)
    expected = 'frame 0;'
    t.equal(result, expected)
    t.end()


@test('progress-bar: draws the last state after 100ms')
def _(t):
    result = _frames(1.0, 1.01, 1.2)
    expected = 'frame 0;frame 2;'
    t.equal(result, expected)
    t.end()


@test('progress_bar: stop gives the errors found before the end')
def _(t):
    formatter = ProgressBarFormatter(io.StringIO())
    formatter.report(_events()[0])
    result = formatter.stop()
    expected = '\r' + 'a.py\n 2:3  error   bad  p/r \n\n'
    t.equal(result, expected)
    t.end()
