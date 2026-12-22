from splin.plugins.functions import remove_useless_lambda as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('functions/remove-useless-lambda: report: remove_useless_lambda')
def _(t):
    t.report(
        'remove_useless_lambda', ["Use 'str' instead of 'lambda'", "Use 'len' instead of 'lambda'"]
    )
    t.end()


@test('functions/remove-useless-lambda: transform: remove_useless_lambda')
def _(t):
    t.transform('remove_useless_lambda')
    t.end()


@test('functions/remove-useless-lambda: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('functions/remove-useless-lambda: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
