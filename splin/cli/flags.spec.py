import io
import os
import re
import subprocess
import tempfile
from pathlib import Path
from unittest import mock

from tapify import test

from splin import cli, exit_codes
from splin.cli._harness import run
from splin.runner import Place, Position

SOURCE = 't.equal(expected, a)\n'
FIXED = 't.equal(a, expected)\n'
RULE = "def report():\n    return 'use g'\n\n\ndef replace():\n    return {'f(__a)': 'g(__a)'}\n"
LATE = (
    'from pathlib import Path\n\n\n'
    "def report():\n    return 'x'\n\n\n"
    'def replace():\n'
    "    if Path('seen').exists():\n        raise KeyboardInterrupt\n"
    "    Path('seen').write_text('')\n    return {}\n"
)
STOP = "def report():\n    return 'x'\n\n\ndef replace():\n    raise KeyboardInterrupt\n"


def _git():
    subprocess.run(['git', 'init', '-q'], check=True)
    subprocess.run(['git', 'add', 'a.spec.py'], check=True)


def _spec(argv, **kwargs):
    return run([*argv, 'a.spec.py'], {'a.spec.py': SOURCE}, **kwargs)


@test('flags: a pattern with no match gives NO_FILES')
def _(t):
    result = run(['nothing*'])[0]
    t.equal(result, exit_codes.NO_FILES)
    t.end()


@test('flags: SPLIN_FILES adds paths')
def _(t):
    code = run(['-f', 'stream'], {'a.spec.py': SOURCE}, {'SPLIN_FILES': 'a.spec.py'})[0]
    t.equal(code, exit_codes.PLACE)
    t.end()


@test('flags: SPLIN_TIME prints the time')
def _(t):
    t.match(_spec(['-f', 'stream'], env={'SPLIN_TIME': '1'})[2], r'time: \d+\.\d{3}s')
    t.end()


@test('flags: the time is not printed by default')
def _(t):
    t.not_match(_spec(['-f', 'stream'])[2], 'time:')
    t.end()


@test('flags: --raw prints an error without decoration')
def _(t):
    result = _spec(['--raw', '-f', 'nope'])[2]
    expected = 'Unknown formatter: nope\n'
    t.equal(result, expected)
    t.end()


@test('flags: an error has a prefix without --raw')
def _(t):
    result = _spec(['-f', 'nope'])[2]
    expected = '🐊 Unknown formatter: nope\n'
    t.equal(result, expected)
    t.end()


@test('flags: --no-worker is accepted')
def _(t):
    result = _spec(['--no-worker', '-f', 'stream'])[0]
    t.equal(result, exit_codes.PLACE)
    t.end()


@test('flags: -f json prints an object')
def _(t):
    t.match(_spec(['-f', 'json'])[1], re.compile(r'^\{\n    "errors": \['))
    t.end()


@test('flags: --rulesdir adds the rules of a directory')
def _(t):
    files = {'rules/swap_f.py': RULE, 'a.py': 'f(1)\n'}
    t.match(
        run(['--rulesdir', 'rules', '-f', 'stream', 'a.py'], files)[1], r'use g  rulesdir/swap-f '
    )
    t.end()


@test('flags: a stop of the user gives WAS_STOP')
def _(t):
    files = {'rules/stop.py': STOP, 'a.py': 'f(1)\n'}
    result = run(['--rulesdir', 'rules', 'a.py'], files)[0]
    t.equal(result, exit_codes.WAS_STOP)
    t.end()


@test('flags: a stop of the user erases the progress bar')
def _(t):
    err = _Tty()
    with tempfile.TemporaryDirectory() as directory:
        previous = Path.cwd()
        os.chdir(directory)
        Path('rules').mkdir()
        Path('rules/stop.py').write_text(LATE)
        names = [f'{index:02}.py' for index in range(11)]
        for name in names:
            Path(name).write_text('f(1)\n')
        try:
            cli.main(
                ['--rulesdir', 'rules', '-f', 'progress_bar', *names],
                out=io.StringIO(),
                err=err,
            )
        finally:
            os.chdir(previous)
    t.ok(err.getvalue().endswith('\r\x1b[2K\x1b[?7h\x1b[?25h'))
    t.end()


@test('flags: a stop of the user prints the errors found before')
def _(t):
    found = ('f(1)\n', [Place('p/r', 'bad', Position(1, 0))])
    files = {'a.py': 'f(1)\n', 'b.py': 'f(1)\n'}
    with mock.patch('splin.cli.runner.writer.splin', side_effect=[found, KeyboardInterrupt]):
        out = run(['-f', 'progress', 'a.py', 'b.py'], files)[1]
    t.match(out, r'a\.py\n 1:0  error   bad')
    t.end()


@test('flags: a stop of the user works with a formatter without stop')
def _(t):
    files = {'rules/stop.py': STOP, 'a.py': 'f(1)\n'}
    code = run(['--rulesdir', 'rules', '-f', 'stream', 'a.py'], files)[0]
    t.equal(code, exit_codes.WAS_STOP)
    t.end()


@test('flags: --transform applies one Replacer')
def _(t):
    out = run(['-t', 'f(__a) -> g(__a)', '-f', 'stream', 'a.py'], {'a.py': 'f(1)\n'})[1]
    t.match(out, r'Transform  transform/transform ')
    t.end()


@test('flags: --transform with --fix changes the file')
def _(t):
    content = run(['-t', 'f(__a) -> g(__a)', '--fix', 'a.py'], {'a.py': 'f(1)\n'})[3]
    result = content['a.py']
    expected = 'g(1)\n'
    t.equal(result, expected)
    t.end()


@test('flags: a transform with no arrow gives INVALID_OPTION')
def _(t):
    result = run(['-t', 'f(__a)', 'a.py'], {'a.py': 'f(1)\n'})[0]
    t.equal(result, exit_codes.INVALID_OPTION)
    t.end()


@test('flags: --staged lints the staged files')
def _(t):
    result = _spec(['--staged', '-f', 'stream'], setup=_git)[0]
    t.equal(result, exit_codes.PLACE)
    t.end()


@test('flags: --staged outside a repository gives CANNOT_LINT_STAGED')
def _(t):
    result = run(['--staged'], {'a.spec.py': SOURCE})[0]
    t.equal(result, exit_codes.CANNOT_LINT_STAGED)
    t.end()


@test('flags: --staged with --fix stages the changes')
def _(t):
    def check():
        _git()
        cli.main(['--staged', '--fix', '-f', 'stream'], out=io.StringIO())
        Path('diff').write_text(
            subprocess.run(
                ['git', 'diff', '--name-only'], check=False, capture_output=True, text=True
            ).stdout
        )

    content = _spec([], setup=check)[3]
    expected = (FIXED, '')
    t.deep_equal((content['a.spec.py'], content['diff']), expected)
    t.end()


@test('flags: a failed stage gives STAGE')
def _(t):
    saved = cli.stage

    def fail(files):
        raise OSError

    vars(cli)['stage'] = fail
    try:
        code = _spec(['--staged', '--fix', '-f', 'stream'], setup=_git)[0]
    finally:
        vars(cli)['stage'] = saved
    t.equal(code, exit_codes.STAGE)
    t.end()


@test('flags: a run outside CI writes the cache')
def _(t):
    t.ok('.splin_cache/cache.json' in _spec(['-f', 'stream'])[3])
    t.end()


@test('flags: --no-cache writes no cache')
def _(t):
    t.not_ok('.splin_cache/cache.json' in _spec(['--no-cache', '-f', 'stream'])[3])
    t.end()


@test('flags: CI writes no cache')
def _(t):
    t.not_ok('.splin_cache/cache.json' in _spec(['-f', 'stream'], env={'CI': '1'})[3])
    t.end()


@test('flags: the cache is a directory, not a file in the root')
def _(t):
    t.not_ok('.splin-cache.json' in _spec(['-f', 'stream'])[3])
    t.end()


@test('flags: a second run reports the cached places')
def _(t):
    def again():
        cli.main(['a.spec.py', '-f', 'stream'], out=io.StringIO())

    out = _spec(['-f', 'stream'], setup=again)[1]
    result = out.count('  error ')
    t.equal(result, 1)
    t.end()


@test('flags: --fresh writes a fresh cache')
def _(t):
    t.ok('.splin_cache/cache.json' in _spec(['--fresh', '-f', 'stream'])[3])
    t.end()


class _Tty(io.StringIO):
    def isatty(self):
        return True


def _colored(env):
    out = _Tty()
    saved = dict(os.environ)
    os.environ.update(env)
    try:
        with tempfile.TemporaryDirectory() as directory:
            previous = Path.cwd()
            os.chdir(directory)
            Path('a.spec.py').write_text(SOURCE)
            try:
                cli.main(['-f', 'dump', '--no-cache', 'a.spec.py'], out=out, err=io.StringIO())
            finally:
                os.chdir(previous)
    finally:
        os.environ.clear()
        os.environ.update(saved)
    return out.getvalue()


@test('flags: a terminal gets color')
def _(t):
    t.match(_colored({'CI': ''}), '\x1b\\[4ma.spec.py')
    t.end()


@test('flags: NO_COLOR turns the color off')
def _(t):
    t.not_match(_colored({'NO_COLOR': '1', 'CI': ''}), '\x1b')
    t.end()
