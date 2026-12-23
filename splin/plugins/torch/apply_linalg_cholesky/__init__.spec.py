from splin.plugins.torch import apply_linalg_cholesky as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-linalg-cholesky: report: apply_linalg_cholesky')
def _(t):
    t.report(
        'apply_linalg_cholesky', ["Use 'torch.linalg.cholesky()' instead of 'torch.cholesky()'"] * 2
    )
    t.end()


@test('torch/apply-linalg-cholesky: transform: apply_linalg_cholesky')
def _(t):
    t.transform('apply_linalg_cholesky')
    t.end()


@test('torch/apply-linalg-cholesky: no report after transform: apply_linalg_cholesky')
def _(t):
    t.no_report_after_transform('apply_linalg_cholesky')
    t.end()


@test('torch/apply-linalg-cholesky: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-linalg-cholesky: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
