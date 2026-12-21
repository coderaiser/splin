from splin.plugins import remove_useless_continue as plugin
from splin.test import create_test

test = create_test(__file__, plugin)
MESSAGE = "Avoid useless 'continue'"


@test('remove-useless-continue: report: remove_useless_continue')
def _(t):
    t.report('remove_useless_continue', [MESSAGE] * 2)
    t.end()


@test('remove-useless-continue: transform: remove_useless_continue')
def _(t):
    t.transform('remove_useless_continue')
    t.end()


@test('remove-useless-continue: transform: only_continue')
def _(t):
    t.transform('only_continue')
    t.end()


@test('remove-useless-continue: no report: no_remove_useless_continue')
def _(t):
    t.no_report('no_remove_useless_continue')
    t.end()


@test('remove-useless-continue: no transform: no_remove_useless_continue')
def _(t):
    t.no_transform('no_remove_useless_continue')
    t.end()
