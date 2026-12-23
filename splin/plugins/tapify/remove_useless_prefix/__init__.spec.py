from splin.plugins.tapify import remove_useless_prefix as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/remove-useless-prefix: report: remove_useless_prefix')
def _(t):
    t.report('remove_useless_prefix', "Remove the useless 'tapify.' prefix")
    t.end()


@test('tapify/remove-useless-prefix: transform: remove_useless_prefix')
def _(t):
    t.transform('remove_useless_prefix')
    t.end()


@test('tapify/remove-useless-prefix: no report: no_remove_useless_prefix')
def _(t):
    t.no_report('no_remove_useless_prefix')
    t.end()


@test('tapify/remove-useless-prefix: no transform: no_remove_useless_prefix')
def _(t):
    t.no_transform('no_remove_useless_prefix')
    t.end()


@test('tapify/remove-useless-prefix: no report: unused')
def _(t):
    t.no_report('unused')
    t.end()


@test('tapify/remove-useless-prefix: no transform: unused')
def _(t):
    t.no_transform('unused')
    t.end()


@test('tapify/remove-useless-prefix: no report: collision')
def _(t):
    t.no_report('collision')
    t.end()


@test('tapify/remove-useless-prefix: no transform: collision')
def _(t):
    t.no_transform('collision')
    t.end()


@test('tapify: remove-useless-prefix: report: routes')
def _(t):
    t.report('routes', ["Remove the useless 'tapify.' prefix"])
    t.end()


@test('tapify: remove-useless-prefix: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
