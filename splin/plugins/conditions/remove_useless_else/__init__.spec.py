from splin.plugins.conditions import remove_useless_else as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Remove useless 'else'"


@test('conditions/remove-useless-else: report: useless')
def _(t):
    t.report('useless', [MESSAGE] * 2)
    t.end()


@test('conditions/remove-useless-else: transform: useless')
def _(t):
    t.transform('useless')
    t.end()


@test('conditions/remove-useless-else: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-useless-else: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions/remove-useless-else: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('conditions: remove-useless-else: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
