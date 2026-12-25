from splin.plugins.tapify import sync_with_name as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/sync-with-name: report: sync_with_name')
def _(t):
    t.report('sync_with_name', "'stub().with_name()' should be synced with the variable name")
    t.end()


@test('tapify/sync-with-name: transform: sync_with_name')
def _(t):
    t.transform('sync_with_name')
    t.end()


@test('tapify/sync-with-name: no report: no_sync_with_name')
def _(t):
    t.no_report('no_sync_with_name')
    t.end()


@test('tapify/sync-with-name: no transform: no_sync_with_name')
def _(t):
    t.no_transform('no_sync_with_name')
    t.end()
