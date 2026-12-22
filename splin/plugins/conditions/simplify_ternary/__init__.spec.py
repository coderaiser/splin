from splin.plugins.conditions import simplify_ternary as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/simplify-ternary: report: simplify_ternary')
def _(t):
    t.report(
        'simplify_ternary',
        [
            'Simplify the ternary',
            'Simplify the ternary',
            'Simplify the ternary',
            'Simplify the ternary',
        ],
    )
    t.end()


@test('conditions/simplify-ternary: transform: simplify_ternary')
def _(t):
    t.transform('simplify_ternary')
    t.end()


@test('conditions/simplify-ternary: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/simplify-ternary: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
