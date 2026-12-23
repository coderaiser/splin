from splin.plugins.numpy import apply_vstack as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-vstack: report: apply_vstack')
def _(t):
    t.report('apply_vstack', "Use 'vstack()' instead of 'row_stack()'")
    t.end()


@test('numpy/apply-vstack: transform: apply_vstack')
def _(t):
    t.transform('apply_vstack')
    t.end()


@test('numpy/apply-vstack: no report after transform: apply_vstack')
def _(t):
    t.no_report_after_transform('apply_vstack')
    t.end()


@test('numpy/apply-vstack: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-vstack: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
