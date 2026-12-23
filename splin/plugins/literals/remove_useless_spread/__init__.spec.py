from splin.plugins.literals import remove_useless_spread as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('literals/remove-useless-spread: report: remove_useless_spread')
def _(t):
    t.report(
        'remove_useless_spread',
        [
            "Remove useless 'list()'",
            "Remove useless 'set()'",
            "Remove useless 'dict()'",
            "Remove useless 'tuple()'",
            "Remove useless 'list()'",
        ],
    )
    t.end()


@test('literals/remove-useless-spread: transform: remove_useless_spread')
def _(t):
    t.transform('remove_useless_spread')
    t.end()


@test('literals/remove-useless-spread: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('literals/remove-useless-spread: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('literals: remove-useless-spread: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
