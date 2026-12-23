from splin.plugins.conditions import simplify as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/simplify: report: same')
def _(t):
    t.report('same', ['Remove equal branches', 'Remove equal branches'])
    t.end()


@test('conditions/simplify: transform: same')
def _(t):
    t.transform('same')
    t.end()


@test('conditions/simplify: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/simplify: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: simplify: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
