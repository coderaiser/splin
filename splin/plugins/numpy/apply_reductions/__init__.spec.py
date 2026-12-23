from splin.plugins.numpy import apply_reductions as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-reductions: report: apply_reductions')
def _(t):
    t.report('apply_reductions', ["Use 'prod()', 'cumprod()', 'all()' and 'any()'"] * 4)
    t.end()


@test('numpy/apply-reductions: transform: apply_reductions')
def _(t):
    t.transform('apply_reductions')
    t.end()


@test('numpy/apply-reductions: no report after transform: apply_reductions')
def _(t):
    t.no_report_after_transform('apply_reductions')
    t.end()


@test('numpy/apply-reductions: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-reductions: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
