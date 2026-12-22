import os
import subprocess
import sys
import tempfile
from pathlib import Path
from types import ModuleType, SimpleNamespace

import tapify
from tapify import test

from splin.test import _operators, _plugin_of, create_test

OPS = {
    'equal': lambda result, expected: (result, expected),
    'deep_equal': lambda result, expected: (result, expected),
    'fail': lambda message: message,
}


def _rule():
    rule = ModuleType('splin.plugins.demo.swap_f')
    vars(rule).update(report=lambda: 'use g', replace=lambda: {'f(__a)': 'g(__a)'})
    return rule


def _fixture(source, fixed=None):
    directory = Path(tempfile.mkdtemp())
    (directory / 'fixture').mkdir()
    (directory / 'fixture' / 'a.py').write_text(source)
    if fixed is not None:
        (directory / 'fixture' / 'a-fix.py').write_text(fixed)
    return directory


def _operator(directory, name):
    return _operators(directory, _plugin_of(_rule()))[name](OPS)


@test('test_module: the plugin takes its names from the rule module')
def _(t):
    plugin = _plugin_of(_rule())
    expected = ('demo', ['swap-f'])
    t.deep_equal((plugin.name, sorted(plugin.rules)), expected)
    t.end()


@test('test_module: a plugin is used as it is')
def _(t):
    plugin = SimpleNamespace(name='demo', rules={'swap-f': _rule()})
    t.ok(_plugin_of(plugin) is plugin)
    t.end()


@test('test_module: transform makes more than one pass')
def _(t):
    directory = _fixture('f(f(1))\n', 'g(g(1))\n')
    result = _operator(directory, 'transform')('a')
    expected = ('g(g(1))\n', 'g(g(1))\n')
    t.deep_equal(
        result,
        expected,
    )
    t.end()


@test('test_module: report gives the messages')
def _(t):
    result = _operator(_fixture('f(1)\n'), 'report')('a', ['use g'])
    expected = (['use g'], ['use g'])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report with a string checks only the first message')
def _(t):
    result = _operator(_fixture('f(1)\nf(2)\n'), 'report')('a', 'use g')
    expected = ('use g', 'use g')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report with a string and no places gives None')
def _(t):
    result = _operator(_fixture('g(1)\n'), 'report')('a', 'use g')
    expected = (None, 'use g')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_report expects no message')
def _(t):
    result = _operator(_fixture('g(1)\n'), 'no_report')('a')
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: transform gives the fixed code and the fixture')
def _(t):
    result = _operator(_fixture('f(1)\n', 'g(1)\n'), 'transform')('a')
    expected = ('g(1)\n', 'g(1)\n')
    t.deep_equal(
        result,
        expected,
    )
    t.end()


@test('test_module: transform writes the fixture when UPDATE is 1')
def _(t):
    directory = _fixture('f(1)\n', 'old\n')
    os.environ['UPDATE'] = '1'
    try:
        _operator(directory, 'transform')('a')
    finally:
        os.environ.pop('UPDATE')
    result = (directory / 'fixture' / 'a-fix.py').read_text()
    expected = 'g(1)\n'
    t.equal(result, expected)
    t.end()


@test('test_module: no_transform expects the same code')
def _(t):
    result = _operator(_fixture('g(1)\n'), 'no_transform')('a')
    expected = ('g(1)\n', 'g(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: create_test gives a test function with the operators')
def _(t):
    extended = create_test(__file__, _rule())
    t.ok(isinstance(extended, type(tapify.test)))
    t.end()


def _options_rule():
    rule = ModuleType('splin.plugins.demo.rename_f')

    def traverse(*, push, options):
        def visit(path):
            if path.node.func.value == options['target']:
                push(path)

        return {'Call': visit}

    def fix(path, options):
        path.node.func.value = options['name']

    vars(rule).update(report=lambda options: options['word'], traverse=traverse, fix=fix)
    return rule


def _options_operator(directory, name):
    return _operators(directory, _plugin_of(_options_rule()))[name](OPS)


HIT = {'target': 'f', 'word': 'bad', 'name': 'h'}
MISS = {'target': 'g', 'word': 'bad', 'name': 'h'}


@test('test_module: report_with_options gives the messages of a rule with options')
def _(t):
    result = _options_operator(_fixture('f(1)\n'), 'report_with_options')('a', ['bad'], HIT)
    expected = (['bad'], ['bad'])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report_with_options with a string checks only the first message')
def _(t):
    result = _options_operator(_fixture('f(1)\nf(2)\n'), 'report_with_options')('a', 'bad', HIT)
    expected = ('bad', 'bad')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report_with_options gives no message when the options skip the code')
def _(t):
    result = _options_operator(_fixture('f(1)\n'), 'report_with_options')('a', [], MISS)
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_report_with_options expects no message')
def _(t):
    result = _options_operator(_fixture('f(1)\n'), 'no_report_with_options')('a', MISS)
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: transform_with_options gives the fixed code and the fixture')
def _(t):
    directory = _fixture('f(1)\n', 'h(1)\n')
    result = _options_operator(directory, 'transform_with_options')('a', HIT)
    expected = ('h(1)\n', 'h(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: transform_with_options writes the fixture when UPDATE is 1')
def _(t):
    directory = _fixture('f(1)\n', 'old\n')
    os.environ['UPDATE'] = '1'
    try:
        _options_operator(directory, 'transform_with_options')('a', HIT)
    finally:
        os.environ.pop('UPDATE')
    result = (directory / 'fixture' / 'a-fix.py').read_text()
    expected = 'h(1)\n'
    t.equal(result, expected)
    t.end()


@test('test_module: no_transform_with_options expects the same code')
def _(t):
    result = _options_operator(_fixture('f(1)\n'), 'no_transform_with_options')('a', MISS)
    expected = ('f(1)\n', 'f(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: a plugin with many rules gets the options of its name for every rule')
def _(t):
    plugin = SimpleNamespace(name='many', rules={'one': _options_rule(), 'two': _options_rule()})
    ops = _operators(_fixture('f(1)\n'), plugin)
    result = ops['report_with_options'](OPS)('a', ['bad', 'bad'], HIT)
    expected = (['bad', 'bad'], ['bad', 'bad'])
    t.deep_equal(result, expected)
    t.end()


def _wrap():
    rule = ModuleType('splin.plugins.demo.wrap_h')
    vars(rule).update(report=lambda: 'wrap', replace=lambda: {'g(__a)': 'h(__a)'})
    return SimpleNamespace(name='extra', rules={'wrap-h': rule})


@test('test_module: transform fails when nothing changes, as in putout')
def _(t):
    directory = _fixture('g(1)\n', 'g(1)\n')
    result = _operator(directory, 'transform')('a')
    expected = "'input' == 'output', use 'no_transform()'"
    t.equal(result, expected)
    t.end()


@test('test_module: transform takes the expected output')
def _(t):
    result = _operator(_fixture('f(1)\n'), 'transform')('a', 'g(1)\n')
    expected = ('g(1)\n', 'g(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: transform takes extra plugins')
def _(t):
    result = _operator(_fixture('f(1)\n'), 'transform')('a', 'h(1)\n', [_wrap()])
    expected = ('h(1)\n', 'h(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report takes extra plugins')
def _(t):
    result = _operator(_fixture('g(1)\n'), 'report')('a', ['wrap'], [_wrap()])
    expected = (['wrap'], ['wrap'])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: report_code checks the source of the call')
def _(t):
    result = _operator(_fixture(''), 'report_code')('f(1)\n', 'use g')
    expected = ('use g', 'use g')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_report_code expects no place')
def _(t):
    result = _operator(_fixture(''), 'no_report_code')('g(1)\n')
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: transform_code compares the fixed source')
def _(t):
    result = _operator(_fixture(''), 'transform_code')('f(1)\n', 'g(1)\n')
    expected = ('g(1)\n', 'g(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_transform_code expects the same source')
def _(t):
    result = _operator(_fixture(''), 'no_transform_code')('g(1)\n')
    expected = ('g(1)\n', 'g(1)\n')
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_report_after_transform checks the fixed source')
def _(t):
    result = _operator(_fixture('f(1)\n'), 'no_report_after_transform')('a')
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


@test('test_module: no_report_after_transform_with_options passes the options')
def _(t):
    result = _operator(_fixture('f(1)\n'), 'no_report_after_transform_with_options')('a', {})
    expected = ([], [])
    t.deep_equal(result, expected)
    t.end()


def _run_uncovered(env):
    spec = (
        'from tapify import test\n'
        'from splin.operator import createTypeChecker\n'
        'from splin.test import create_test\n'
        "check = createTypeChecker(['Name', 'Call'])\n"
        "@test('a: b')\n"
        'def _(t):\n'
        "    t.ok(check({'type': 'Name'}))\n"
        '    t.end()\n'
    )
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'a.spec.py'
        path.write_text(spec)
        command = [sys.executable, '-m', 'tapify', str(path), '-f', 'tap']
        environment = {**os.environ, 'SPLIN_INSTRUMENT': env}
        return subprocess.run(command, env=environment, capture_output=True, check=False)


@test('splin: test: an uncovered checker fails the run')
def _(t):
    result = _run_uncovered('1').returncode
    expected = 1
    t.equal(result, expected)
    t.end()


@test('splin: test: no coverage without SPLIN_INSTRUMENT')
def _(t):
    result = _run_uncovered('').returncode
    expected = 0
    t.equal(result, expected)
    t.end()
