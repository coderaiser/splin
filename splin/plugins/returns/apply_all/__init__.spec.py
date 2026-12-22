from splin.plugins.returns import apply_all as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('returns/apply-all: report: all')
def _(t):
    t.report('all', ["Use 'all' instead of 'for'"] * 2)
    t.end()


@test('returns/apply-all: transform: all')
def _(t):
    t.transform('all')
    t.end()


@test('returns/apply-all: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/apply-all: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
