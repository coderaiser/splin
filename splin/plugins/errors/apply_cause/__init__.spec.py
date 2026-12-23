from splin.plugins.errors import apply_cause as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('errors/apply-cause: report: apply_cause')
def _(t):
    t.report(
        'apply_cause',
        [
            "Use 'from' to keep the cause of the error",
            "Use 'from' to keep the cause of the error",
        ],
    )
    t.end()


@test('errors/apply-cause: transform: apply_cause')
def _(t):
    t.transform('apply_cause')
    t.end()


@test('errors/apply-cause: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('errors/apply-cause: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('errors: apply-cause: report: routes')
def _(t):
    t.report('routes', ["Use 'from' to keep the cause of the error"])
    t.end()


@test('errors: apply-cause: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
