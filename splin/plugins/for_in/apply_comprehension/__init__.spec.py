from splin.plugins.for_in import apply_comprehension as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/apply-comprehension: report: apply_comprehension')
def _(t):
    t.report(
        'apply_comprehension',
        ["Use a comprehension instead of 'append()'", "Use a comprehension instead of 'append()'"],
    )
    t.end()


@test('for-in/apply-comprehension: transform: apply_comprehension')
def _(t):
    t.transform('apply_comprehension')
    t.end()


@test('for-in/apply-comprehension: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-comprehension: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('for-in: apply-comprehension: no transform: nineteen_routes')
def _(t):
    t.no_transform('nineteen_routes')
    t.end()
