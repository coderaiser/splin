from splin.plugins import remove_breakpoint as plugin
from splin.test import create_test

test = create_test(__file__, plugin)
MESSAGE = "Avoid 'breakpoint()' call"


@test('remove-breakpoint: report: remove_breakpoint')
def _(t):
    t.report('remove_breakpoint', [MESSAGE] * 3)
    t.end()


@test('remove-breakpoint: transform: remove_breakpoint')
def _(t):
    t.transform('remove_breakpoint')
    t.end()


@test('remove-breakpoint: transform: only_statement')
def _(t):
    t.transform('only_statement')
    t.end()


@test('remove-breakpoint: no report: no_remove_breakpoint')
def _(t):
    t.no_report('no_remove_breakpoint')
    t.end()


@test('remove-breakpoint: no transform: no_remove_breakpoint')
def _(t):
    t.no_transform('no_remove_breakpoint')
    t.end()
