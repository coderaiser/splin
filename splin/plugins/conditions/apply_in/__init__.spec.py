from splin.plugins.conditions import apply_in as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-in: report: apply_in')
def _(t):
    t.report(
        'apply_in', ["Use 'in' instead of a chain of '=='", "Use 'in' instead of a chain of '=='"]
    )
    t.end()


@test('conditions/apply-in: transform: apply_in')
def _(t):
    t.transform('apply_in')
    t.end()


@test('conditions/apply-in: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-in: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: apply-in: report: routes')
def _(t):
    t.report('routes', ["Use 'in' instead of a chain of '=='"])
    t.end()


@test('conditions: apply-in: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
