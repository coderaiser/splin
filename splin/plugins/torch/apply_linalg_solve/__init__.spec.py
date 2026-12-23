from splin.plugins.torch import apply_linalg_solve as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-linalg-solve: report: apply_linalg_solve')
def _(t):
    t.report('apply_linalg_solve', "Use 'torch.linalg.solve()' instead of 'torch.solve()'")
    t.end()


@test('torch/apply-linalg-solve: transform: apply_linalg_solve')
def _(t):
    t.transform('apply_linalg_solve')
    t.end()


@test('torch/apply-linalg-solve: no report after transform: apply_linalg_solve')
def _(t):
    t.no_report_after_transform('apply_linalg_solve')
    t.end()


@test('torch/apply-linalg-solve: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-linalg-solve: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
