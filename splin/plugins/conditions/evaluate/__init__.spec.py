from splin.plugins.conditions import evaluate as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/evaluate: report: evaluate')
def _(t):
    t.report(
        'evaluate',
        [
            "'a' is a constant, remove the condition",
            "'b' is a constant, remove the condition",
            "'b' is a constant, remove the condition",
        ],
    )
    t.end()


@test('conditions/evaluate: transform: evaluate')
def _(t):
    t.transform('evaluate')
    t.end()


@test('conditions/evaluate: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/evaluate: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
