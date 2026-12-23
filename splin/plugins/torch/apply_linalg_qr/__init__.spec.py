from splin.plugins.torch import apply_linalg_qr as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-linalg-qr: report: apply_linalg_qr')
def _(t):
    t.report('apply_linalg_qr', ["Use 'torch.linalg.qr()' instead of 'torch.qr()'"] * 3)
    t.end()


@test('torch/apply-linalg-qr: transform: apply_linalg_qr')
def _(t):
    t.transform('apply_linalg_qr')
    t.end()


@test('torch/apply-linalg-qr: no report after transform: apply_linalg_qr')
def _(t):
    t.no_report_after_transform('apply_linalg_qr')
    t.end()


@test('torch/apply-linalg-qr: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-linalg-qr: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
