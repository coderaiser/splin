from splin.plugins.torch import apply_amp_grad_scaler as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-amp-grad-scaler: report: apply_amp_grad_scaler')
def _(t):
    t.report('apply_amp_grad_scaler', ["Use 'torch.amp.GradScaler()'"] * 2)
    t.end()


@test('torch/apply-amp-grad-scaler: transform: apply_amp_grad_scaler')
def _(t):
    t.transform('apply_amp_grad_scaler')
    t.end()


@test('torch/apply-amp-grad-scaler: no report after transform: apply_amp_grad_scaler')
def _(t):
    t.no_report_after_transform('apply_amp_grad_scaler')
    t.end()


@test('torch/apply-amp-grad-scaler: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-amp-grad-scaler: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
