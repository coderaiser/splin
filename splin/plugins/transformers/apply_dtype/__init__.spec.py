from splin.plugins.transformers import apply_dtype as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/apply-dtype: report: apply_dtype')
def _(t):
    t.report('apply_dtype', "Use 'dtype' instead of 'torch_dtype'")
    t.end()


@test('transformers/apply-dtype: transform: apply_dtype')
def _(t):
    t.transform('apply_dtype')
    t.end()


@test('transformers/apply-dtype: no report after transform: apply_dtype')
def _(t):
    t.no_report_after_transform('apply_dtype')
    t.end()


@test('transformers/apply-dtype: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/apply-dtype: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
