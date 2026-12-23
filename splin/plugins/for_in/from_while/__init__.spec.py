from splin.plugins.for_in import from_while as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/from-while: report: while')
def _(t):
    t.report('while', ["Use 'for' instead of 'while'", "Use 'for' instead of 'while'"])
    t.end()


@test('for-in/from-while: transform: while')
def _(t):
    t.transform('while')
    t.end()


@test('for-in/from-while: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/from-while: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('for-in: from-while: no transform: branch_routes')
def _(t):
    t.no_transform('branch_routes')
    t.end()
