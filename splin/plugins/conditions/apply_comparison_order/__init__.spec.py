from splin.plugins.conditions import apply_comparison_order as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-comparison-order: report: order')
def _(t):
    t.report(
        'order',
        [
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
        ],
    )
    t.end()


@test('conditions/apply-comparison-order: transform: order')
def _(t):
    t.transform('order')
    t.end()


@test('conditions/apply-comparison-order: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-comparison-order: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: apply-comparison-order: report: routes')
def _(t):
    t.report(
        'routes',
        [
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
            'Put the value on the right side of the comparison',
        ],
    )
    t.end()


@test('conditions: apply-comparison-order: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
