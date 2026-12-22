from splin.plugins.for_in import for_length as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/for-length: report: length')
def _(t):
    t.report('length', ["Use 'for item in' instead of index", "Use 'for item in' instead of index"])
    t.end()


@test('for-in/for-length: transform: length')
def _(t):
    t.transform('length')
    t.end()


@test('for-in/for-length: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/for-length: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
