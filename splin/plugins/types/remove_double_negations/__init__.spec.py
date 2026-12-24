from splin.plugins.types import remove_double_negations as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/remove-double-negations: report: remove_double_negations')
def _(t):
    t.report(
        'remove_double_negations',
        [
            "Remove double 'not'",
            "Remove double 'not'",
        ],
    )
    t.end()


@test('types/remove-double-negations: transform: remove_double_negations')
def _(t):
    t.transform('remove_double_negations')
    t.end()


@test('types/remove-double-negations: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/remove-double-negations: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
