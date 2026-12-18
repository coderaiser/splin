from splin.plugins.tapify import remove_useless_condition as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-useless-condition: report: remove_useless_condition')
def _(t):
    t.report('remove_useless_condition', 'Remove a useless condition')
    t.end()


@test('tapify/remove-useless-condition: transform: remove_useless_condition')
def _(t):
    t.transform('remove_useless_condition')
    t.end()


@test('tapify/remove-useless-condition: no report: no_remove_useless_condition')
def _(t):
    t.no_report('no_remove_useless_condition')
    t.end()


@test('tapify/remove-useless-condition: no transform: no_remove_useless_condition')
def _(t):
    t.no_transform('no_remove_useless_condition')
    t.end()
