from splin.plugins.errors import apply_not_implemented_error as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('errors/apply-not-implemented-error: transform: apply_not_implemented_error')
def _(t):
    t.transform('apply_not_implemented_error')
    t.end()


@test('errors/apply-not-implemented-error: report: apply_not_implemented_error')
def _(t):
    t.report('apply_not_implemented_error', "Raise 'NotImplementedError', not 'NotImplemented'")
    t.end()


@test('errors/apply-not-implemented-error: no report after transform: apply_not_implemented_error')
def _(t):
    t.no_report_after_transform('apply_not_implemented_error')
    t.end()


@test('errors/apply-not-implemented-error: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('errors/apply-not-implemented-error: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
