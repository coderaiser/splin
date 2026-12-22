from splin.plugins.strings import apply_in as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/apply-in: report: apply_in')
def _(t):
    t.report(
        'apply_in',
        [
            "Use 'in' instead of 'find()'",
            "Use 'in' instead of 'find()'",
            "Use 'in' instead of 'find()'",
        ],
    )
    t.end()


@test('strings/apply-in: transform: apply_in')
def _(t):
    t.transform('apply_in')
    t.end()


@test('strings/apply-in: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/apply-in: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
