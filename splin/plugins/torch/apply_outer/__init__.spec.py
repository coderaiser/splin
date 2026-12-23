from splin.plugins.torch import apply_outer as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-outer: report: apply_outer')
def _(t):
    t.report('apply_outer', "Use 'outer()' instead of 'ger()'")
    t.end()


@test('torch/apply-outer: transform: apply_outer')
def _(t):
    t.transform('apply_outer')
    t.end()


@test('torch/apply-outer: no report after transform: apply_outer')
def _(t):
    t.no_report_after_transform('apply_outer')
    t.end()


@test('torch/apply-outer: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-outer: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
