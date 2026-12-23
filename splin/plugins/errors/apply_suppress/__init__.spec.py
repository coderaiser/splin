from splin.plugins.errors import apply_suppress as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('errors/apply-suppress: report: apply_suppress')
def _(t):
    t.report(
        'apply_suppress',
        [
            "Use 'suppress()' instead of 'try' with 'pass'",
            "Use 'suppress()' instead of 'try' with 'pass'",
        ],
    )
    t.end()


@test('errors/apply-suppress: transform: apply_suppress')
def _(t):
    t.transform('apply_suppress')
    t.end()


@test('errors/apply-suppress: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('errors/apply-suppress: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('errors/apply-suppress: transform: bare')
def _(t):
    t.transform('bare')
    t.end()


@test('errors/apply-suppress: transform: imported')
def _(t):
    t.transform('imported')
    t.end()


@test('errors: apply-suppress: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
