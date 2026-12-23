from splin.plugins.imports import remove_useless_alias as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Remove useless alias of '{}'"


@test('imports/remove-useless-alias: report: alias')
def _(t):
    t.report(
        'alias',
        [
            MESSAGE.format('os'),
            MESSAGE.format('b'),
        ],
    )
    t.end()


@test('imports/remove-useless-alias: transform: alias')
def _(t):
    t.transform('alias')
    t.end()


@test('imports/remove-useless-alias: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('imports/remove-useless-alias: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('imports: remove-useless-alias: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
