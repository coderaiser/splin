from splin.plugins.numpy import apply_isin as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-isin: report: apply_isin')
def _(t):
    t.report('apply_isin', ["Use 'np.isin().ravel()' instead of 'np.in1d()'"] * 2)
    t.end()


@test('numpy/apply-isin: transform: apply_isin')
def _(t):
    t.transform('apply_isin')
    t.end()


@test('numpy/apply-isin: no report after transform: apply_isin')
def _(t):
    t.no_report_after_transform('apply_isin')
    t.end()


@test('numpy/apply-isin: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-isin: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
