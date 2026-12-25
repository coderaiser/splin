from splin.plugins.tapify import convert_called_with_args as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-called-with-args: report: convert_called_with_args')
def _(t):
    t.report('convert_called_with_args', "Use a list as args to 'called_with()'")
    t.end()


@test('tapify/convert-called-with-args: transform: convert_called_with_args')
def _(t):
    t.transform('convert_called_with_args')
    t.end()


@test('tapify/convert-called-with-args: no report: no_convert_called_with_args')
def _(t):
    t.no_report('no_convert_called_with_args')
    t.end()


@test('tapify/convert-called-with-args: no transform: no_convert_called_with_args')
def _(t):
    t.no_transform('no_convert_called_with_args')
    t.end()
