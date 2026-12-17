from splin.plugins.tapify import remove_only as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-only: report')
def _(t):
    t.report('remove_only', 'Avoid \'test.only\'')
    t.end()


@test('tapify/remove-only: transform')
def _(t):
    t.transform('remove_only')
    t.end()


@test('tapify/remove-only: no report')
def _(t):
    t.no_report('no_remove_only')
    t.end()


@test('tapify/remove-only: no transform')
def _(t):
    t.no_transform('no_remove_only')
    t.end()
