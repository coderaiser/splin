from splin.plugins.conditions import remove_zero as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-zero: report: zero')
def _(t):
    t.report(
        'zero',
        [
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
        ],
    )
    t.end()


@test('conditions/remove-zero: transform: zero')
def _(t):
    t.transform('zero')
    t.end()


@test('conditions/remove-zero: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-zero: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: remove-zero: report: routes')
def _(t):
    t.report(
        'routes',
        [
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
            "Use truthiness instead of 'len()' with zero",
        ],
    )
    t.end()


@test('conditions: remove-zero: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
