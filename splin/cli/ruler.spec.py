from tapify import test

from splin import exit_codes
from splin.cli._harness import run

RULE = 'tapify/switch-expected-with-result'
SOURCE = 't.equal(expected, a)\n'


def _config(argv, files=None):
    return run(argv, files)[3].get('.splin.toml')


@test('ruler: --disable writes the rule to a new config')
def _(t):
    result = _config(['--disable', 'a/b'])
    expected = '[rules]\n"a/b" = "off"\n'
    t.equal(result, expected)
    t.end()


@test('ruler: --enable keeps the options and the other sections')
def _(t):
    files = {'.splin.toml': 'plugins = []\n\n[rules]\n"a/b" = ["off", {x = [1]}]\n'}
    result = _config(['--enable', 'a/b'], files)
    expected = 'plugins = []\n\n[rules]\n"a/b" = ["on", {x = [1]}]\n'
    t.equal(result, expected)
    t.end()


@test('ruler: --disable edits tool.splin of pyproject.toml')
def _(t):
    files = {'pyproject.toml': '[project]\nname = "a"\n\n[tool.splin.rules]\nc = "off"\n'}
    result = run(['--disable', 'd'], files)[3]['pyproject.toml']
    expected = '[project]\nname = "a"\n\n[tool.splin.rules]\nc = "off"\nd = "off"\n'
    t.equal(result, expected)
    t.end()


@test('ruler: a config that cannot be edited gives INVALID_CONFIG')
def _(t):
    result = run(['--disable', 'b'], {'.splin.toml': 'rules = {a = "off"}\n'})[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('ruler: --match moves the rules to match')
def _(t):
    files = {'.splin.toml': '[rules]\na = "off"\n'}
    result = _config(['--match', '*.spec.py'], files)
    expected = '[match]\n"*.spec.py" = {a = "off"}\n'
    t.equal(result, expected)
    t.end()


@test('ruler: --disable-all turns off the rules that report')
def _(t):
    result = _config(['--disable-all', 'a.spec.py'], {'a.spec.py': SOURCE})
    expected = f'[rules]\n"{RULE}" = "off"\n'
    t.equal(result, expected)
    t.end()


@test('ruler: --enable-all turns on the rules that are off')
def _(t):
    files = {'a.py': 'x = 1\n', '.splin.toml': '[rules]\na = "off"\n'}
    result = _config(['--enable-all', 'a.py'], files)
    expected = '[rules]\na = "on"\n'
    t.equal(result, expected)
    t.end()


@test('ruler: --disable-all with a config that cannot be edited gives INVALID_CONFIG')
def _(t):
    files = {'a.py': 'x = 1\n', '.splin.toml': 'rules = {a = "off"}\n'}
    result = run(['--disable-all', 'a.py'], files)[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('ruler: a toggle with --fix gives RULER_WITH_FIX')
def _(t):
    result = run(['--fix', '--enable', 'a'])[0]
    t.equal(result, exit_codes.RULER_WITH_FIX)
    t.end()


@test('ruler: --disable-all with no path gives RULER_NO_FILES')
def _(t):
    result = run(['--disable-all'])[0]
    t.equal(result, exit_codes.RULER_NO_FILES)
    t.end()


@test('ruler: a pyproject.toml with no tool.splin stays')
def _(t):
    files = {'pyproject.toml': '[project]\nname = "a"\n'}
    result = run(['--disable', 'd'], files)[3]
    expected = {**files, '.splin.toml': '[rules]\nd = "off"\n'}
    t.deep_equal(result, expected)
    t.end()


@test('ruler: --match of an inline rules table gives INVALID_CONFIG')
def _(t):
    result = run(['--match', '*.py'], {'.splin.toml': 'rules = {a = "off"}\n'})[0]
    t.equal(result, exit_codes.INVALID_CONFIG)
    t.end()


@test('ruler: --disable-all does not turn off the parser')
def _(t):
    result = _config(['--disable-all', 'a.py'], {'a.py': 'x = (\n'})
    expected = '\n'
    t.equal(result, expected)
    t.end()
