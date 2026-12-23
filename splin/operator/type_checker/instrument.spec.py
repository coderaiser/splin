from pathlib import Path

from tapify import test

from splin.operator.type_checker.instrument import instrument
from splin.operator.type_checker.report import report
from splin.operator.type_checker.when_tests_ends import when_tests_ends
from splin.types import isName


@test('operator: type-checker: coverage')
def _(t):
    coverage = {}
    on = {'SPLIN_INSTRUMENT': '1'}
    checker = instrument(
        ['Call', isName], lambda _path, _options: (0, True), env=on, coverage=coverage
    )
    checker({})
    _code, message = report(coverage)
    t.match(message, 'index: 2\nisName')
    t.end()


@test('operator: type-checker: coverage: none')
def _(t):
    check = instrument(['Call'], lambda _path, _options: (None, False), env={})
    result = check({})
    t.not_ok(result)
    t.end()


@test('operator: type-checker: report: tuple')
def _(t):
    coverage = {'a.py:1': (set(), [('+', isName)])}
    _, message = report(coverage)
    t.ok("('+', isName)" in message)
    t.end()


@test('operator: type-checker: when tests end')
def _(t):
    written = []
    when_tests_ends(log=written.append, coverage={})
    expected = ['# 🌴 Checkers Covered\n']
    t.deep_equal(written, expected)
    t.end()


@test('operator: type-checker: when tests end: global')
def _(t):
    written = []
    when_tests_ends(log=written.append)
    result = len(written)
    t.equal(result, 1)
    t.end()


@test('operator: type-checker: instrument: its own specs are not recorded')
def _(t):
    coverage = {}
    on = {'SPLIN_INSTRUMENT': '1'}
    specs = str(Path(__file__).with_name('__init__.spec.py'))
    code = compile("instrument(['Call'], None, env=on, coverage=coverage)", specs, 'exec')
    wrapper = compile('def make(): exec(code)\nmake()', specs, 'exec')
    exec(wrapper, {'instrument': instrument, 'on': on, 'coverage': coverage, 'code': code})
    expected = {}
    t.deep_equal(coverage, expected)
    t.end()


@test('operator: type-checker: report: line of the route')
def _(t):
    path = Path(__file__).parent / 'fixture' / 'multiline.py'
    coverage = {f'{path}:1': ({0}, ['+: -> Name', '+: -> Integer'])}
    _, message = report(coverage)
    t.ok(f'at {path}:4\n' in message)
    t.end()


@test('operator: type-checker: report: no call on the line')
def _(t):
    path = Path(__file__).parent / 'fixture' / 'multiline.py'
    coverage = {f'{path}:9': (set(), ['+: -> Name'])}
    _, message = report(coverage)
    t.ok(f'at {path}:9\n' in message)
    t.end()
