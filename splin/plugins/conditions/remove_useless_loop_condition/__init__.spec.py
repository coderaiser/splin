from splin.plugins.conditions import remove_useless_loop_condition as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-useless-loop-condition: report: remove_useless_loop_condition')
def _(t):
    t.report(
        'remove_useless_loop_condition',
        [
            'Remove the condition that the loop already checks',
            'Remove the condition that the loop already checks',
        ],
    )
    t.end()


@test('conditions/remove-useless-loop-condition: transform: remove_useless_loop_condition')
def _(t):
    t.transform('remove_useless_loop_condition')
    t.end()


@test('conditions/remove-useless-loop-condition: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-useless-loop-condition: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
