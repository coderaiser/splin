from splin.plugins.conditions import remove_useless_operand as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-useless-operand: transform: remove_useless_operand')
def _(t):
    t.transform('remove_useless_operand')
    t.end()


@test('conditions/remove-useless-operand: report: remove_useless_operand')
def _(t):
    t.report('remove_useless_operand', 'Use an augmented assignment')
    t.end()


@test('conditions/remove-useless-operand: no report after transform: remove_useless_operand')
def _(t):
    t.no_report_after_transform('remove_useless_operand')
    t.end()


@test('conditions/remove-useless-operand: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-useless-operand: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
