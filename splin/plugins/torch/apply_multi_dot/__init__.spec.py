from splin.plugins.torch import apply_multi_dot as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-multi-dot: report: apply_multi_dot')
def _(t):
    t.report(
        'apply_multi_dot', ["Use 'torch.linalg.multi_dot()' instead of 'torch.chain_matmul()'"] * 2
    )
    t.end()


@test('torch/apply-multi-dot: transform: apply_multi_dot')
def _(t):
    t.transform('apply_multi_dot')
    t.end()


@test('torch/apply-multi-dot: no report after transform: apply_multi_dot')
def _(t):
    t.no_report_after_transform('apply_multi_dot')
    t.end()


@test('torch/apply-multi-dot: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-multi-dot: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
