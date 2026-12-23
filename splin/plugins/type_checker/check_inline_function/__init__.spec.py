from splin.plugins.type_checker import check_inline_function as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = 'Declare the function outside of createTypeChecker()'


@test('type-checker: check-inline-function: report: check_inline_function')
def _(t):
    t.report('check_inline_function', [MESSAGE] * 3)
    t.end()


@test('type-checker: check-inline-function: report: bare')
def _(t):
    t.report('bare', [MESSAGE])
    t.end()


@test('type-checker: check-inline-function: no report: no_inline')
def _(t):
    t.no_report('no_inline')
    t.end()
