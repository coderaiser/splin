from splin.plugins.dicts import apply_get as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('dicts/apply-get: report: apply_get')
def _(t):
    t.report(
        'apply_get',
        ["Use 'get()' instead of the condition", "Use 'get()' instead of the condition"],
    )
    t.end()


@test('dicts/apply-get: transform: apply_get')
def _(t):
    t.transform('apply_get')
    t.end()


@test('dicts/apply-get: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('dicts/apply-get: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('dicts: apply-get: report: routes')
def _(t):
    t.report(
        'routes',
        [
            "Use 'get()' instead of the condition",
            "Use 'get()' instead of the condition",
            "Use 'get()' instead of the condition",
        ],
    )
    t.end()


@test('dicts: apply-get: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
