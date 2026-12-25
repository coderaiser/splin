from splin.plugins.tapify import remove_useless_undefined as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-useless-undefined: report: remove_useless_undefined')
def _(t):
    t.report('remove_useless_undefined', "Avoid useless 'returns(None)'")
    t.end()


@test('tapify/remove-useless-undefined: transform: remove_useless_undefined')
def _(t):
    t.transform('remove_useless_undefined')
    t.end()


@test('tapify/remove-useless-undefined: no report: no_remove_useless_undefined')
def _(t):
    t.no_report('no_remove_useless_undefined')
    t.end()


@test('tapify/remove-useless-undefined: no transform: no_remove_useless_undefined')
def _(t):
    t.no_transform('no_remove_useless_undefined')
    t.end()
