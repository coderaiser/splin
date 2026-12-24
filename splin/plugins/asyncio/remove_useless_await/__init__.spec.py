from splin.plugins.asyncio import remove_useless_await as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('asyncio/remove-useless-await: report: remove_useless_await')
def _(t):
    t.report(
        'remove_useless_await',
        [
            "Remove 'await' of a value that is not awaitable",
            "Remove 'await' of a value that is not awaitable",
            "Remove 'await' of a value that is not awaitable",
        ],
    )
    t.end()


@test('asyncio/remove-useless-await: transform: remove_useless_await')
def _(t):
    t.transform('remove_useless_await')
    t.end()


@test('asyncio/remove-useless-await: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('asyncio/remove-useless-await: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
