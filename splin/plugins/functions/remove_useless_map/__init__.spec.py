from splin.plugins.functions import remove_useless_map as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('functions/remove-useless-map: report: remove_useless_map')
def _(t):
    t.report(
        'remove_useless_map',
        [
            "Remove useless 'map()'",
            "Remove useless 'map()'",
            "Remove useless 'map()'",
        ],
    )
    t.end()


@test('functions/remove-useless-map: transform: remove_useless_map')
def _(t):
    t.transform('remove_useless_map')
    t.end()


@test('functions/remove-useless-map: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('functions/remove-useless-map: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
