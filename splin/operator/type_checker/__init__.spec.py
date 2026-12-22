from types import SimpleNamespace

from tapify import test

from splin import template
from splin.operator import createTypeChecker, is_type_exists
from splin.operator.type_checker.instrument import get_coverage, instrument
from splin.operator.type_checker.report import report
from splin.operator.type_checker.when_tests_ends import when_tests_ends
from splin.types import isName


@test('operator: type-checker: type')
def _(t):
    check = createTypeChecker(['Module', 'Name'])
    result = check({'type': 'Module'})
    t.ok(result)
    t.end()


@test('operator: type-checker: no match')
def _(t):
    check = createTypeChecker(['Module'])
    result = check({'type': 'Name'})
    t.not_ok(result)
    t.end()


@test('operator: type-checker: node')
def _(t):
    check = createTypeChecker(['Name'])
    result = check(template('a'))
    t.ok(result)
    t.end()


@test('operator: type-checker: function')
def _(t):
    check = createTypeChecker([isName])
    result = check(template('a'))
    t.ok(result)
    t.end()


@test('operator: type-checker: not type')
def _(t):
    check = createTypeChecker(['+: parent -> !Call'])
    result = check({})
    t.ok(result)
    t.end()


@test('operator: type-checker: missing type')
def _(t):
    check = createTypeChecker(['+: parent -> Call'])
    result = check({})
    t.not_ok(result)
    t.end()


@test('operator: type-checker: not function')
def _(t):
    check = createTypeChecker([('+: parent -> !', len)])
    result = check({})
    t.ok(result)
    t.end()


@test('operator: type-checker: parentPath')
def _(t):
    check = createTypeChecker(['+: parentPath -> Call'])
    result = check({'parentPath': {'type': 'Call'}})
    t.ok(result)
    t.end()


@test('operator: type-checker: index')
def _(t):
    check = createTypeChecker(['+: a.1 -> +'])
    result = check({'a': [0, 1]})
    t.ok(result)
    t.end()


@test('operator: type-checker: index out of range')
def _(t):
    check = createTypeChecker(['+: a.5.b -> -'])
    result = check({'a': [0]})
    t.ok(result)
    t.end()


@test('operator: type-checker: length')
def _(t):
    check = createTypeChecker([('+: a.length', '=', 2)])
    result = check({'a': [0, 1]})
    t.ok(result)
    t.end()


@test('operator: type-checker: falsy')
def _(t):
    check = createTypeChecker(['+: a -> -'])
    result = check({'a': []})
    t.ok(result)
    t.end()


@test('operator: type-checker: comparisons')
def _(t):
    check = createTypeChecker(
        [
            ('-: a', '<', 2),
            ('-: a', '>', 3),
            ('-: a', '<=', 2),
            ('-: a', '>=', 4),
            ('+: a', '!=', 4),
        ]
    )
    result = check({'a': 3})
    t.ok(result)
    t.end()


@test('operator: type-checker: comparison: missing')
def _(t):
    check = createTypeChecker([('+: a', '>', 2)])
    result = check({})
    t.not_ok(result)
    t.end()


@test('operator: type-checker: comparison: function')
def _(t):
    check = createTypeChecker([('+: a', '=', lambda _value, options: options)])
    result = check({'a': 1}, 1)
    t.ok(result)
    t.end()


@test('operator: type-checker: options')
def _(t):
    check = createTypeChecker([('+', lambda _path, options: options)])
    result = check({}, True)
    t.ok(result)
    t.end()


@test('operator: type-checker: nested')
def _(t):
    is_a = createTypeChecker(['Call'])
    check = createTypeChecker([('+', is_a)])
    result = check({'type': 'Call'})
    t.ok(result)
    t.end()


@test('operator: type-checker: one tuple')
def _(t):
    check = createTypeChecker([('+: -> Call',)])
    result = check({'type': 'Call'})
    t.ok(result)
    t.end()


@test('operator: type-checker: one argument only')
def _(t):
    check = createTypeChecker([str])
    result = check(1)
    t.ok(result)
    t.end()


@test('operator: type-checker: no success')
def _(t):
    try:
        createTypeChecker(['-: -> Name'])
        result = None
    except ValueError as error:
        result = str(error)
    expected = "Type checker has no successful route ('+'), it will always fail"
    t.equal(result, expected)
    t.end()


@test('operator: type-checker: wrong not')
def _(t):
    try:
        createTypeChecker([('+: -> a', isName)])
        result = None
    except ValueError as error:
        result = str(error)
    expected = "'!' or nothing expected after '->', got 'a' in: '+: -> a'"
    t.equal(result, expected)
    t.end()


@test('operator: type-checker: no arrow')
def _(t):
    try:
        createTypeChecker(['+: Name'])
        result = None
    except ValueError as error:
        result = str(error)
    expected = "Type name includes ':', most likely the arrow ' -> ' is missing: '+: Name'"
    t.equal(result, expected)
    t.end()


@test('operator: type-checker: unknown comparison')
def _(t):
    try:
        createTypeChecker([('+: a', '~', 1)])
        result = None
    except ValueError as error:
        result = str(error)
    expected = "Unknown comparison: '~'"
    t.equal(result, expected)
    t.end()


@test('operator: type-checker: path')
def _(t):
    check = createTypeChecker(['+: parent -> Call'])
    result = check(SimpleNamespace(parent=SimpleNamespace(node=template('f(a)'))))
    t.ok(result)
    t.end()


@test('operator: type-checker: is_type_exists')
def _(t):
    result = [is_type_exists(name) for name in ('Name', 'BaseExpression', 'Nmae')]
    expected = [True, False, False]
    t.deep_equal(result, expected)
    t.end()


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
    result = get_coverage()
    expected = {}
    t.deep_equal(result, expected)
    t.end()


@test('operator: type-checker: parentPath of a path')
def _(t):
    check = createTypeChecker(['+: parentPath -> Name'])
    result = check(SimpleNamespace(parent=template('a')))
    t.ok(result)
    t.end()
