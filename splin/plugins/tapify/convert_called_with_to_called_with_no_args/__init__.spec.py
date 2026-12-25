from splin.plugins.tapify import convert_called_with_to_called_with_no_args as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-called-with-to-called-with-no-args: report: without_args')
def _(t):
    t.report(
        'without_args',
        "Use 't.called_with_no_args()' when arguments are absent",
    )
    t.end()


@test('tapify/convert-called-with-to-called-with-no-args: transform: without_args')
def _(t):
    t.transform('without_args')
    t.end()


@test('tapify/convert-called-with-to-called-with-no-args: no report: no_without_args')
def _(t):
    t.no_report('no_without_args')
    t.end()


@test('tapify/convert-called-with-to-called-with-no-args: no transform: no_without_args')
def _(t):
    t.no_transform('no_without_args')
    t.end()
