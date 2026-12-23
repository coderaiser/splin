from splin.plugins.asyncio import add_missing_async as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('asyncio/add-missing-async: report: async')
def _(t):
    t.report('async', ["Add missing 'async' to 'f'", "Add missing 'async' to 'm'"])
    t.end()


@test('asyncio/add-missing-async: transform: async')
def _(t):
    t.transform('async')
    t.end()


@test('asyncio/add-missing-async: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('asyncio/add-missing-async: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('asyncio: add-missing-async: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
