import io
import os
import re
import tempfile
from pathlib import Path
from unittest import mock

from tapify import test

from splin import exit_codes
from splin.cli import main
from splin.cli._harness import run
from splin.formatter import create_formatter

SOURCE = 't.equal(expected, a)\n'
POSITION = re.compile(r'^a\.spec\.py\n 1:0 ')
POSITION_AND_RULE = re.compile(r'^a\.spec\.py\n 1:0 .* tapify/switch-expected-with-result \n')
FIXED = 't.equal(a, expected)\n'


def _run(argv, files=None, env=None):
    return run(argv, files, env)


def _spec(argv, files=None, **kwargs):
    return _run([*argv, 'a.spec.py'], {'a.spec.py': SOURCE, **(files or {})}, **kwargs)


def _chosen(argv, env=None):
    names = []

    def create(name, **options):
        names.append(name)
        return create_formatter(name, **options)

    with mock.patch.dict(os.environ, env or {}):
        for name in {'CI', 'SPLIN_FORMATTER'} - set(env or {}):
            os.environ.pop(name, None)
        main(argv, out=io.StringIO(), err=io.StringIO(), create=create)
    return names[0]


@test('cli: --help prints the usage')
def _(t):
    t.match(_run(['--help'])[1], 'Usage: splin')
    t.end()


@test('cli: --version prints the version')
def _(t):
    t.match(_run(['-v'])[1], re.compile(r'^v\d+\.\d+\.\d+'))
    t.end()


@test('cli: an unknown flag gives INVALID_OPTION')
def _(t):
    result = _run(['--unknown'])[0]
    t.equal(result, exit_codes.INVALID_OPTION)
    t.end()


@test('cli: no path gives OK')
def _(t):
    result = _run([])[0]
    t.equal(result, exit_codes.OK)
    t.end()


@test('cli: a place gives PLACE')
def _(t):
    result = _spec([])[0]
    t.equal(result, exit_codes.PLACE)
    t.end()


@test('cli: the stream formatter prints the position')
def _(t):
    t.match(
        _spec(['-f', 'stream'])[1],
        POSITION_AND_RULE,
    )
    t.end()


@test('cli: the default formatter is progress_bar')
def _(t):
    result = _chosen([])
    expected = 'progress_bar'
    t.equal(result, expected)
    t.end()


@test('cli: SPLIN_FORMATTER chooses the formatter')
def _(t):
    t.match(_spec([], env={'SPLIN_FORMATTER': 'dump'})[1], r'✖ 1 error in 1 file')
    t.end()


@test('cli: --format wins over SPLIN_FORMATTER')
def _(t):
    t.match(_spec(['-f', 'stream'], env={'SPLIN_FORMATTER': 'dump'})[1], POSITION)
    t.end()


@test('cli: CI chooses the stream formatter')
def _(t):
    result = _chosen([], {'CI': '1'})
    expected = 'stream'
    t.equal(result, expected)
    t.end()


@test('cli: --no-ci turns the CI rule off')
def _(t):
    result = _chosen(['--no-ci'], {'CI': '1'})
    expected = 'progress_bar'
    t.equal(result, expected)
    t.end()


@test('cli: an unknown formatter gives NO_FORMATTER')
def _(t):
    result = _spec(['-f', 'nope'])[0]
    t.equal(result, exit_codes.NO_FORMATTER)
    t.end()


@test('cli: check mode does not change the file')
def _(t):
    result = _spec([])[3]['a.spec.py']
    t.equal(result, SOURCE)
    t.end()


@test('cli: --fix changes the file')
def _(t):
    result = _spec(['--fix'])[3]['a.spec.py']
    t.equal(result, FIXED)
    t.end()


@test('cli: --fix gives OK when nothing stays')
def _(t):
    result = _spec(['--fix'])[0]
    t.equal(result, exit_codes.OK)
    t.end()


@test('cli: a file that does not match the config has no place')
def _(t):
    result = _run(['a.py'], {'a.py': SOURCE})[0]
    t.equal(result, exit_codes.OK)
    t.end()


@test('cli: --no-config turns all rules on')
def _(t):
    result = _run(['--no-config', '--plugins', 'tapify', 'a.py'], {'a.py': SOURCE})[0]
    t.equal(result, exit_codes.PLACE)
    t.end()


@test('cli: --plugins does not repeat a plugin of the config')
def _(t):
    result = _spec(['--plugins', 'tapify', '-f', 'stream'])[1].count('  error ')
    t.equal(result, 1)
    t.end()


@test('cli: the config can turn a rule off')
def _(t):
    config = {'.splin.toml': '[rules]\n"tapify/switch-expected-with-result" = "off"\n'}
    result = _run(['a.spec.py'], {'a.spec.py': SOURCE, **config})[0]
    t.equal(result, exit_codes.OK)
    t.end()


@test('cli: a bad config gives INVALID_CONFIG')
def _(t):
    result = _run(['a.py'], {'a.py': SOURCE, '.splin.toml': 'plugins = ['})[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('cli: a missing plugin gives CANNOT_LOAD_PROCESSOR')
def _(t):
    result = _spec(['--plugins', 'nope'])[0]
    t.equal(result, exit_codes.CANNOT_LOAD_PROCESSOR)
    t.end()


@test('cli: a syntax error is a place of the parser rule')
def _(t):
    code, out, _err, _files = _run(['-f', 'stream', 'a.py'], {'a.py': 'x = (\n'})
    t.ok(code == exit_codes.PLACE and ' parser' in out)
    t.end()


@test('cli: a syntax error does not stop the run')
def _(t):
    files = {'a.py': 'x = (\n', 'b.spec.py': SOURCE}
    out = _run(['-f', 'stream', 'a.py', 'b.spec.py'], files)[1]
    t.match(out, r'b\.spec\.py')
    t.end()


@test('cli: a file with no change is not written')
def _(t):
    path = Path(tempfile.mkdtemp()) / 'a.spec.py'
    path.write_text('x = 1\n')
    before = path.stat().st_mtime_ns
    main(['--fix', str(path)], out=io.StringIO(), err=io.StringIO())
    result = path.stat().st_mtime_ns
    t.equal(result, before)
    t.end()


@test('cli: main reads sys.argv with no argument')
def _(t):
    import sys

    saved = sys.argv
    sys.argv = ['splin', '--version']
    try:
        code = main(out=io.StringIO())
    finally:
        sys.argv = saved
    t.equal(code, 0)
    t.end()


@test('cli: a file that the config ignores is not linted')
def _(t):
    files = {'a.spec.py': SOURCE, '.splin.toml': 'ignore = ["a.*"]'}
    result = _run(['a.spec.py'], files)[0]
    t.equal(result, exit_codes.OK)
    t.end()


@test('cli: the options of a rule in the config reach the rule')
def _(t):
    files = {
        'a.py': 'foo(1)\n',
        '.splin.toml': (
            "plugins = []\n[rules]\n'rulesdir/no-foo' = ['on', {exclude = 'foo(__a)'}]\n"
        ),
        'rules/no_foo.py': (
            "def report():\n    return 'no foo'\n\n\n"
            "def replace():\n    return {'foo(__a)': 'bar(__a)'}\n"
        ),
    }
    code = _run(['--rulesdir', 'rules', 'a.py'], files)[0]
    t.equal(code, exit_codes.OK)
    t.end()


@test('cli: venv is not linted')
def _(t):
    files = {'venv/a.spec.py': SOURCE}
    result = _run(['--fix', '.'], files)[3]['venv/a.spec.py']
    t.equal(result, SOURCE)
    t.end()


@test('cli: an unknown key in the config gives INVALID_CONFIG')
def _(t):
    result = _spec([], files={'.splin.toml': 'plugin = ["x"]'})[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('cli: a bad nested config gives INVALID_CONFIG')
def _(t):
    files = {'sub/a.py': 'x = 1\n', 'sub/.splin.toml': 'plugin = 1'}
    result = _run(['sub/a.py'], files)[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('cli: a bad nested config found while linting gives INVALID_CONFIG')
def _(t):
    files = {'sub/a.py': 'x = 1\n', 'sub/.splin.toml': 'rules = 1'}
    result = _run(['--no-cache', 'sub/a.py'], files)[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('cli: SPLIN_TIME prints the time of each rule')
def _(t):
    err = _spec([], env={'SPLIN_TIME': '1'})[2]
    t.match(err, r'tapify/switch-expected-with-result: \d+\.\d{3}s')
    t.end()


@test('cli: DEBUG prints the time of each rule for each file')
def _(t):
    err = _spec([], env={'DEBUG': 'splin:runner:*'})[2]
    t.match(err, r'splin:runner:tapify/switch-expected-with-result a\.spec\.py \d+\.\d{3}ms')
    t.end()
