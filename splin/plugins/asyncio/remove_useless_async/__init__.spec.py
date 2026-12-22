from splin.plugins.asyncio import remove_useless_async as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Remove useless 'async' of '{}'"


@test('asyncio/remove-useless-async: report: useless')
def _(t):
    t.report(
        'useless',
        [
            MESSAGE.format('_one'),
            MESSAGE.format('_unused'),
        ],
    )
    t.end()


@test('asyncio/remove-useless-async: transform: useless')
def _(t):
    t.transform('useless')
    t.end()


@test('asyncio/remove-useless-async: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('asyncio/remove-useless-async: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
