from splin.plugins.classes import remove_useless_constructor as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/remove-useless-constructor: report: remove_useless_constructor')
def _(t):
    t.report(
        'remove_useless_constructor', ["Remove useless '__init__'", "Remove useless '__init__'"]
    )
    t.end()


@test('classes/remove-useless-constructor: transform: remove_useless_constructor')
def _(t):
    t.transform('remove_useless_constructor')
    t.end()


@test('classes/remove-useless-constructor: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/remove-useless-constructor: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('classes: remove-useless-constructor: no transform: nineteen_routes')
def _(t):
    t.no_transform('nineteen_routes')
    t.end()
