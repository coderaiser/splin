from splin.plugins.conditions import apply_chain_comparison as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-chain-comparison: report: apply_chain_comparison')
def _(t):
    t.report('apply_chain_comparison', ['Chain the comparisons', 'Chain the comparisons'])
    t.end()


@test('conditions/apply-chain-comparison: transform: apply_chain_comparison')
def _(t):
    t.transform('apply_chain_comparison')
    t.end()


@test('conditions/apply-chain-comparison: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-chain-comparison: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: apply-chain-comparison: report: branch_routes')
def _(t):
    t.report('branch_routes', ['Chain the comparisons'])
    t.end()


@test('conditions: apply-chain-comparison: transform: branch_routes')
def _(t):
    t.transform('branch_routes')
    t.end()
