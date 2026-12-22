from splin.plugins.classes import remove_useless_object as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/remove-useless-object: report: remove_useless_object')
def _(t):
    t.report(
        'remove_useless_object',
        ["Remove useless 'object' base class", "Remove useless 'object' base class"],
    )
    t.end()


@test('classes/remove-useless-object: transform: remove_useless_object')
def _(t):
    t.transform('remove_useless_object')
    t.end()


@test('classes/remove-useless-object: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/remove-useless-object: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
