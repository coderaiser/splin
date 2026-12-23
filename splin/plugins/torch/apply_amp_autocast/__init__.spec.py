from splin.plugins.torch import apply_amp_autocast as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-amp-autocast: report: apply_amp_autocast')
def _(t):
    t.report('apply_amp_autocast', ["Use 'torch.amp.autocast()'"] * 3)
    t.end()


@test('torch/apply-amp-autocast: transform: apply_amp_autocast')
def _(t):
    t.transform('apply_amp_autocast')
    t.end()


@test('torch/apply-amp-autocast: no report after transform: apply_amp_autocast')
def _(t):
    t.no_report_after_transform('apply_amp_autocast')
    t.end()


@test('torch/apply-amp-autocast: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-amp-autocast: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
