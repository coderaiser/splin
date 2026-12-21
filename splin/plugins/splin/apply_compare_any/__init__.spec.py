from splin.plugins.splin import apply_compare_any as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use 'compare_any()' instead of 'or' with 'compare()'"


@test('splin/apply-compare-any: report: apply_compare_any')
def _(t):
    t.report('apply_compare_any', MESSAGE)
    t.end()


@test('splin/apply-compare-any: report: several')
def _(t):
    t.report('several', MESSAGE)
    t.end()


@test('splin/apply-compare-any: report: append')
def _(t):
    t.report('append', MESSAGE)
    t.end()


@test('splin/apply-compare-any: transform: apply_compare_any')
def _(t):
    t.transform('apply_compare_any')
    t.end()


@test('splin/apply-compare-any: transform: several')
def _(t):
    t.transform('several')
    t.end()


@test('splin/apply-compare-any: transform: append')
def _(t):
    t.transform('append')
    t.end()


@test('splin/apply-compare-any: no report: different_path')
def _(t):
    t.no_report('different_path')
    t.end()


@test('splin/apply-compare-any: no transform: different_path')
def _(t):
    t.no_transform('different_path')
    t.end()


@test('splin/apply-compare-any: no report: not_list')
def _(t):
    t.no_report('not_list')
    t.end()


@test('splin/apply-compare-any: no transform: not_list')
def _(t):
    t.no_transform('not_list')
    t.end()


@test('splin/apply-compare-any: no report: and_operator')
def _(t):
    t.no_report('and_operator')
    t.end()


@test('splin/apply-compare-any: no transform: and_operator')
def _(t):
    t.no_transform('and_operator')
    t.end()


@test('splin/apply-compare-any: no report: empty_list')
def _(t):
    t.no_report('empty_list')
    t.end()


@test('splin/apply-compare-any: no transform: empty_list')
def _(t):
    t.no_transform('empty_list')
    t.end()
