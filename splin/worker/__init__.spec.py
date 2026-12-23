import io
import os
import signal
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path
from unittest import mock

from tapify import test

from splin import exit_codes
from splin.formatters.memory import MemoryFormatter
from splin.worker import _child, _Painter, _spawn, _Stream, is_traced, start

SPAWN_MS = 30_000
SOURCE = 'import os\n'


@contextmanager
def _project(source=SOURCE):
    previous = Path.cwd()
    with mock.patch.dict(os.environ), tempfile.TemporaryDirectory() as directory:
        for name in ('CI', 'SPLIN_FORMATTER', 'SPLIN_FILES', 'SPLIN_TIME'):
            os.environ.pop(name, None)
        os.chdir(directory)
        Path('a.py').write_text(source)
        try:
            yield
        finally:
            os.chdir(previous)


def _spawned(argv, source=SOURCE):
    out, err = io.StringIO(), io.StringIO()
    with _project(source):
        code = _spawn(argv, out, err)
    return code, out.getvalue(), err.getvalue()


class _Connection(list):
    def send(self, item):
        self.append(item)


def _served(argv):
    connection = _Connection()
    code = None
    with _project():
        try:
            _child(argv, connection, (False, False))
        except SystemExit as error:
            code = error.code
    return code, connection


@test('worker: draws the report of the child', timeout=SPAWN_MS)
def _(t):
    code, out, _ = _spawned(['.', '-f', 'json', '--no-cache'])
    result = (code, 'a.py' in out)
    expected = (exit_codes.PLACE, True)
    t.deep_equal(result, expected)
    t.end()


@test('worker: passes the errors of the child to err', timeout=SPAWN_MS)
def _(t):
    code, _, err = _spawned(['nothing.py'])
    result = (code, 'nothing.py' in err)
    expected = (exit_codes.NO_FILES, True)
    t.deep_equal(result, expected)
    t.end()


@test('worker: child sends the name of the formatter')
def _(t):
    result = _served(['.', '-f', 'json', '--no-cache'])[1][0]
    expected = ('formatter', ('json', False))
    t.deep_equal(result, expected)
    t.end()


@test('worker: child exits with the code of the run')
def _(t):
    result = _served(['.', '-f', 'json', '--no-cache'])[0]
    t.equal(result, exit_codes.PLACE)
    t.end()


@test('worker: child keeps the memory formatter')
def _(t):
    made = []
    with mock.patch('splin.worker.main', lambda *_, **kw: made.append(kw['create'])):
        _served([])
    result = made[0]('memory', stream=None, colors=False)
    t.ok(isinstance(result, MemoryFormatter))
    t.end()


@test('worker: child forwards a stop of the formatter')
def _(t):
    def interrupted(*_, **kw):
        kw['create']('progress_bar', stream=None, colors=False).stop()

    with mock.patch('splin.worker.main', interrupted):
        result = _served([])[1][-1]
    expected = ('stop', None)
    t.deep_equal(result, expected)
    t.end()


@test('worker: painter prints the errors on a stop of the formatter')
def _(t):
    out = io.StringIO()
    painter = _Painter(out, io.StringIO())
    painter.formatter = mock.Mock()
    painter.formatter.stop.return_value = 'errors'
    painter.paint('stop', None)
    result = out.getvalue()
    expected = 'errors'
    t.equal(result, expected)
    t.end()


class _Process:
    def __init__(self, exitcode=0, alive=False):
        self.exitcode = exitcode
        self.alive = alive
        self.killed = False

    def start(self):
        return None

    def join(self, _timeout=None):
        return None

    def is_alive(self):
        return self.alive

    def kill(self):
        self.killed = True


def _faked(process, received):
    receiver = mock.Mock()
    receiver.recv.side_effect = received
    context = mock.Mock()
    context.Pipe.return_value = (receiver, mock.Mock())
    context.Process.return_value = process
    err = io.StringIO()
    with mock.patch('multiprocessing.get_context', return_value=context):
        code = _spawn([], io.StringIO(), err)
    return code, err.getvalue()


@test('worker: Ctrl+C kills a child that does not stop')
def _(t):
    process = _Process(alive=True)
    code = _faked(process, KeyboardInterrupt)[0]
    result = (code, process.killed)
    expected = (exit_codes.WAS_STOP, True)
    t.deep_equal(result, expected)
    t.end()


@test('worker: names the signal that stopped the child')
def _(t):
    code, err = _faked(_Process(exitcode=-signal.SIGTERM), EOFError)
    result = (code, 'SIGTERM' in err)
    expected = (exit_codes.UNHANDLED, True)
    t.deep_equal(result, expected)
    t.end()


def _started(argv, *, traced=False):
    with (
        mock.patch('splin.worker.is_traced', return_value=traced),
        mock.patch('splin.worker.main', return_value='main'),
        mock.patch('splin.worker._spawn', return_value='worker'),
    ):
        return start(argv, out=io.StringIO(), err=io.StringIO())


@test('worker: start uses a worker')
def _(t):
    result = _started(['.'])
    expected = 'worker'
    t.equal(result, expected)
    t.end()


@test('worker: start stays in the process')
def _(t):
    cases = (['--no-worker'], ['--help'], ['--version'], ['--unknown'])
    result = [_started(argv) for argv in cases] + [_started(['.'], traced=True)]
    expected = ['main'] * 5
    t.deep_equal(result, expected)
    t.end()


@test('worker: start reads sys.argv')
def _(t):
    with mock.patch.object(sys, 'argv', ['splin', '--no-worker']):
        result = _started(None)
    expected = 'main'
    t.equal(result, expected)
    t.end()


@test('worker: is_traced sees a trace function')
def _(t):
    with mock.patch.object(sys, 'gettrace', return_value=print):
        result = is_traced()
    t.ok(result)
    t.end()


@test('worker: a stream of the child reports the terminal of the parent')
def _(t):
    result = _Stream(_Connection(), 'out', True).isatty()
    t.ok(result)
    t.end()


@test('worker: a stream of the child has nothing to flush')
def _(t):
    connection = _Connection()
    _Stream(connection, 'out', False).flush()
    expected = []
    result = list(connection)
    t.deep_equal(result, expected)
    t.end()


@test('worker: painter writes nothing for an empty report')
def _(t):
    out = io.StringIO()
    painter = _Painter(out, io.StringIO())
    painter.formatter = mock.Mock(report=mock.Mock(return_value=None))
    painter.paint('report', None)
    result = out.getvalue()
    expected = ''
    t.equal(result, expected)
    t.end()


@test('worker: a stream of the child sends the text')
def _(t):
    connection = _Connection()
    _Stream(connection, 'err', False).write('text')
    result = list(connection)
    expected = [('err', 'text')]
    t.deep_equal(result, expected)
    t.end()
