from splin.plugins.conditions import apply_early_return as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-early-return: transform: apply_early_return')
def _(t):
    t.transform('apply_early_return')
    t.end()


@test('conditions/apply-early-return: report: apply_early_return')
def _(t):
    t.report('apply_early_return', "Use an early 'return' instead of 'else'")
    t.end()


@test('conditions/apply-early-return: no report after transform: apply_early_return')
def _(t):
    t.no_report_after_transform('apply_early_return')
    t.end()


@test('conditions/apply-early-return: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-early-return: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: apply-early-return: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()


@test('conditions: apply-early-return: no transform: noted_footer')
def _(t):
    t.no_transform('noted_footer')
    t.end()
