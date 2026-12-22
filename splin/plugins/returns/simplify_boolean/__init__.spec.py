from splin.plugins.returns import simplify_boolean as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = 'Simplify boolean return'


@test('returns/simplify-boolean: report: boolean')
def _(t):
    t.report('boolean', [MESSAGE] * 3)
    t.end()


@test('returns/simplify-boolean: transform: boolean')
def _(t):
    t.transform('boolean')
    t.end()


@test('returns/simplify-boolean: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/simplify-boolean: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
