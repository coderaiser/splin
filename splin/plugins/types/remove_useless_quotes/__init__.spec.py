from splin.plugins.types import remove_useless_quotes as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/remove-useless-quotes: report: remove_useless_quotes')
def _(t):
    t.report(
        'remove_useless_quotes',
        ['Remove useless quotes of the annotation', 'Remove useless quotes of the annotation'],
    )
    t.end()


@test('types/remove-useless-quotes: transform: remove_useless_quotes')
def _(t):
    t.transform('remove_useless_quotes')
    t.end()


@test('types/remove-useless-quotes: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/remove-useless-quotes: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
