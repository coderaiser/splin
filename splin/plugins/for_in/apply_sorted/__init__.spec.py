from splin.plugins.for_in import apply_sorted as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/apply-sorted: report: apply_sorted')
def _(t):
    t.report(
        'apply_sorted',
        [
            "Use 'sorted()' instead of 'sort()'",
            "Use 'sorted()' instead of 'sort()'",
        ],
    )
    t.end()


@test('for-in/apply-sorted: transform: apply_sorted')
def _(t):
    t.transform('apply_sorted')
    t.end()


@test('for-in/apply-sorted: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-sorted: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
