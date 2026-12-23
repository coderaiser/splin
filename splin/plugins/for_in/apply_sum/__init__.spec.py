from splin.plugins.for_in import apply_sum as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/apply-sum: report: apply_sum')
def _(t):
    t.report(
        'apply_sum',
        [
            "Use 'sum()' instead of the loop",
            "Use 'sum()' instead of the loop",
        ],
    )
    t.end()


@test('for-in/apply-sum: transform: apply_sum')
def _(t):
    t.transform('apply_sum')
    t.end()


@test('for-in/apply-sum: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-sum: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('for-in: apply-sum: no transform: nineteen_routes')
def _(t):
    t.no_transform('nineteen_routes')
    t.end()
