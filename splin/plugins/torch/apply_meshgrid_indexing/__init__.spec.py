from splin.plugins.torch import apply_meshgrid_indexing as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('torch/apply-meshgrid-indexing: report: apply_meshgrid_indexing')
def _(t):
    t.report('apply_meshgrid_indexing', ["Pass 'indexing' to 'torch.meshgrid()'"] * 2)
    t.end()


@test('torch/apply-meshgrid-indexing: transform: apply_meshgrid_indexing')
def _(t):
    t.transform('apply_meshgrid_indexing')
    t.end()


@test('torch/apply-meshgrid-indexing: no report after transform: apply_meshgrid_indexing')
def _(t):
    t.no_report_after_transform('apply_meshgrid_indexing')
    t.end()


@test('torch/apply-meshgrid-indexing: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('torch/apply-meshgrid-indexing: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
