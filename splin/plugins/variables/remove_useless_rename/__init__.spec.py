from splin.plugins.variables import remove_useless_rename as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/remove-useless-rename: report: rename')
def _(t):
    message = "Use 'a' instead of its second name 'b'"
    t.report('rename', [message, message])
    t.end()


@test('variables/remove-useless-rename: transform: rename')
def _(t):
    t.transform('rename')
    t.end()


@test('variables/remove-useless-rename: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('variables/remove-useless-rename: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('variables: remove-useless-rename: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
