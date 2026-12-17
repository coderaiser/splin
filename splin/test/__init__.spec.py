import os
import tempfile
from pathlib import Path
from types import ModuleType, SimpleNamespace

import tapify
from tapify import test

from splin.test import _operators, _plugin_of, create_test

OPS = {
    'equal': lambda result, expected: (result, expected),
    'deep_equal': lambda result, expected: (result, expected),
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
    t.equal(result, 'g(1)\n')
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
