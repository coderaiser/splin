from splin.plugins.tapify import remove_useless_not_called_args as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-useless-not-called-args: report: remove_useless_not_called_args')
def _(t):
    t.report('remove_useless_not_called_args', "Remove useless 'not_called' args")
    t.end()


@test('tapify/remove-useless-not-called-args: transform: remove_useless_not_called_args')
def _(t):
    t.transform('remove_useless_not_called_args')
    t.end()


@test('tapify/remove-useless-not-called-args: no report: no_remove_useless_not_called_args')
def _(t):
    t.no_report('no_remove_useless_not_called_args')
    t.end()


@test('tapify/remove-useless-not-called-args: no transform: no_remove_useless_not_called_args')
def _(t):
    t.no_transform('no_remove_useless_not_called_args')
    t.end()


@test('tapify/remove-useless-not-called-args: transform: many')
def _(t):
    t.transform('many')
    t.end()
