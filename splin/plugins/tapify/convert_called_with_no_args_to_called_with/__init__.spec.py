from splin.plugins.tapify import convert_called_with_no_args_to_called_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-called-with-no-args-to-called-with: report: with_args')
def _(t):
    t.report(
        'with_args',
        "Use 't.called_with()' when arguments are present",
    )
    t.end()


@test('tapify/convert-called-with-no-args-to-called-with: transform: with_args')
def _(t):
    t.transform('with_args')
    t.end()


@test('tapify/convert-called-with-no-args-to-called-with: no report: no_with_args')
def _(t):
    t.no_report('no_with_args')
    t.end()


@test('tapify/convert-called-with-no-args-to-called-with: no transform: no_with_args')
def _(t):
    t.no_transform('no_with_args')
    t.end()


@test('tapify/convert-called-with-no-args-to-called-with: transform: many')
def _(t):
    t.transform('many')
    t.end()
