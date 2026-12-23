from splin.plugins.files import apply_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('files/apply-with: report: apply_with')
def _(t):
    t.report('apply_with', ["Use 'with' to close 'f'"])
    t.end()


@test('files/apply-with: transform: apply_with')
def _(t):
    t.transform('apply_with')
    t.end()


@test('files/apply-with: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('files/apply-with: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('files: apply-with: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()


@test('files: apply-with: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
