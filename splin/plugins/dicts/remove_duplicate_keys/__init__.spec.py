from splin.plugins.dicts import remove_duplicate_keys as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('dicts/remove-duplicate-keys: report: remove_duplicate_keys')
def _(t):
    t.report('remove_duplicate_keys', ["Remove duplicate key 'a'", 'Remove duplicate key 1'])
    t.end()


@test('dicts/remove-duplicate-keys: transform: remove_duplicate_keys')
def _(t):
    t.transform('remove_duplicate_keys')
    t.end()


@test('dicts/remove-duplicate-keys: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('dicts/remove-duplicate-keys: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('dicts: remove-duplicate-keys: report: routes')
def _(t):
    t.report('routes', ['Remove duplicate key 1.5'])
    t.end()


@test('dicts: remove-duplicate-keys: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
