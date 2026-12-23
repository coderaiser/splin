from splin.plugins.torch import apply_clip_grad_norm as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-clip-grad-norm: report: apply_clip_grad_norm')
def _(t):
    t.report('apply_clip_grad_norm', "Use 'clip_grad_norm_()' instead of 'clip_grad_norm()'")
    t.end()


@test('torch/apply-clip-grad-norm: transform: apply_clip_grad_norm')
def _(t):
    t.transform('apply_clip_grad_norm')
    t.end()


@test('torch/apply-clip-grad-norm: no report after transform: apply_clip_grad_norm')
def _(t):
    t.no_report_after_transform('apply_clip_grad_norm')
    t.end()


@test('torch/apply-clip-grad-norm: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-clip-grad-norm: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
