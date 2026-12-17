from splin.plugins.tapify import remove_skip as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-skip: report')
def _(t):
    t.report('remove_skip', 'Remove "test.skip"')
    t.end()


@test('tapify/remove-skip: transform')
def _(t):
    t.transform('remove_skip')
    t.end()


@test('tapify/remove-skip: no report')
def _(t):
    t.no_report('no_remove_skip')
    t.end()


@test('tapify/remove-skip: no transform')
def _(t):
    t.no_transform('no_remove_skip')
    t.end()
