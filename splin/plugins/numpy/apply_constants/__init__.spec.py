from splin.plugins.numpy import apply_constants as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-constants: report: apply_constants')
def _(t):
    t.report('apply_constants', ["Use 'np.nan' and 'np.inf'"] * 2)
    t.end()


@test('numpy/apply-constants: transform: apply_constants')
def _(t):
    t.transform('apply_constants')
    t.end()


@test('numpy/apply-constants: no report after transform: apply_constants')
def _(t):
    t.no_report_after_transform('apply_constants')
    t.end()


@test('numpy/apply-constants: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-constants: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
