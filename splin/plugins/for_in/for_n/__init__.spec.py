from splin.plugins.for_in import for_n as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/for-n: report: n')
def _(t):
    t.report('n', ["Use 'for item in' instead of the length variable"])
    t.end()


@test('for-in/for-n: transform: n')
def _(t):
    t.transform('n')
    t.end()


@test('for-in/for-n: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/for-n: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
