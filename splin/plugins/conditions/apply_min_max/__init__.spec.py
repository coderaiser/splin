from splin.plugins.conditions import apply_min_max as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-min-max: report: apply_min_max')
def _(t):
    t.report(
        'apply_min_max',
        [
            "Use 'min()' instead of the condition",
            "Use 'max()' instead of the condition",
            "Use 'min()' instead of the condition",
        ],
    )
    t.end()


@test('conditions/apply-min-max: transform: apply_min_max')
def _(t):
    t.transform('apply_min_max')
    t.end()


@test('conditions/apply-min-max: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-min-max: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: apply-min-max: report: routes')
def _(t):
    t.report('routes', ["Use 'min()' instead of the condition"])
    t.end()


@test('conditions: apply-min-max: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
