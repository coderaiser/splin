from splin.plugins.asyncio import add_missing_await as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Add missing 'await' before '{}'"


@test('asyncio/add-missing-await: report: missing')
def _(t):
    t.report(
        'missing',
        [
            MESSAGE.format('load'),
            MESSAGE.format('asyncio.sleep'),
            MESSAGE.format('self.save'),
        ],
    )
    t.end()


@test('asyncio/add-missing-await: transform: missing')
def _(t):
    t.transform('missing')
    t.end()


@test('asyncio/add-missing-await: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('asyncio/add-missing-await: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
