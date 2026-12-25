from splin.plugins.errors import remove_useless_raise_name as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('errors/remove-useless-raise-name: transform: remove_useless_raise_name')
def _(t):
    t.transform('remove_useless_raise_name')
    t.end()


@test('errors/remove-useless-raise-name: report: remove_useless_raise_name')
def _(t):
    t.report('remove_useless_raise_name', "Use 'raise' to raise the caught error again")
    t.end()


@test('errors/remove-useless-raise-name: no report after transform: remove_useless_raise_name')
def _(t):
    t.no_report_after_transform('remove_useless_raise_name')
    t.end()


@test('errors/remove-useless-raise-name: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('errors/remove-useless-raise-name: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
