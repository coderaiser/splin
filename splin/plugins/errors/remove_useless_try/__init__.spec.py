from splin.plugins.errors import remove_useless_try as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('errors/remove-useless-try: report: remove_useless_try')
def _(t):
    t.report('remove_useless_try', ["Remove useless 'try'", "Remove useless 'try'"])
    t.end()


@test('errors/remove-useless-try: transform: remove_useless_try')
def _(t):
    t.transform('remove_useless_try')
    t.end()


@test('errors/remove-useless-try: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('errors/remove-useless-try: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('errors: remove-useless-try: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
