from splin.plugins.numpy import apply_trapezoid as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-trapezoid: report: apply_trapezoid')
def _(t):
    t.report('apply_trapezoid', "Use 'trapezoid()' instead of 'trapz()'")
    t.end()


@test('numpy/apply-trapezoid: transform: apply_trapezoid')
def _(t):
    t.transform('apply_trapezoid')
    t.end()


@test('numpy/apply-trapezoid: no report after transform: apply_trapezoid')
def _(t):
    t.no_report_after_transform('apply_trapezoid')
    t.end()


@test('numpy/apply-trapezoid: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-trapezoid: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
