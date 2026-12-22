from splin.plugins.conditions import apply_match as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/apply-match: report: apply_match')
def _(t):
    t.report(
        'apply_match', ["Use 'match' instead of 'if' chain", "Use 'match' instead of 'if' chain"]
    )
    t.end()


@test('conditions/apply-match: transform: apply_match')
def _(t):
    t.transform('apply_match')
    t.end()


@test('conditions/apply-match: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/apply-match: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
