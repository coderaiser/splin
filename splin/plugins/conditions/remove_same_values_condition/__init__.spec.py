from splin.plugins.conditions import remove_same_values_condition as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-same-values-condition: report: remove_same_values_condition')
def _(t):
    t.report(
        'remove_same_values_condition',
        [
            'Remove the condition that is always true',
            'Remove the condition that is always true',
        ],
    )
    t.end()


@test('conditions/remove-same-values-condition: transform: remove_same_values_condition')
def _(t):
    t.transform('remove_same_values_condition')
    t.end()


@test('conditions/remove-same-values-condition: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-same-values-condition: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
