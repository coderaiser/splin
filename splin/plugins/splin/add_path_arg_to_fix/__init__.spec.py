from splin.plugins.splin import add_path_arg_to_fix as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-path-arg-to-fix: report: add_path_arg_to_fix')
def _(t):
    t.report('add_path_arg_to_fix', "Add 'path' argument to 'fix'")
    t.end()


@test('splin/add-path-arg-to-fix: transform: add_path_arg_to_fix')
def _(t):
    t.transform('add_path_arg_to_fix')
    t.end()


@test('splin/add-path-arg-to-fix: report: async')
def _(t):
    t.report('async', "Add 'path' argument to 'fix'")
    t.end()


@test('splin/add-path-arg-to-fix: transform: async')
def _(t):
    t.transform('async')
    t.end()


@test('splin/add-path-arg-to-fix: report: lambda')
def _(t):
    t.report('lambda', "Add 'path' argument to 'fix'")
    t.end()


@test('splin/add-path-arg-to-fix: transform: lambda')
def _(t):
    t.transform('lambda')
    t.end()


@test('splin/add-path-arg-to-fix: report: not_member')
def _(t):
    t.report('not_member', "Add 'path' argument to 'fix'")
    t.end()


@test('splin/add-path-arg-to-fix: transform: not_member')
def _(t):
    t.transform('not_member')
    t.end()


@test('splin/add-path-arg-to-fix: report: nested_scopes')
def _(t):
    t.report('nested_scopes', "Add 'path' argument to 'fix'")
    t.end()


@test('splin/add-path-arg-to-fix: transform: nested_scopes')
def _(t):
    t.transform('nested_scopes')
    t.end()


@test('splin/add-path-arg-to-fix: no report: no_add_path_arg_to_fix')
def _(t):
    t.no_report('no_add_path_arg_to_fix')
    t.end()


@test('splin/add-path-arg-to-fix: no transform: no_add_path_arg_to_fix')
def _(t):
    t.no_transform('no_add_path_arg_to_fix')
    t.end()


@test('splin/add-path-arg-to-fix: no report: empty_body')
def _(t):
    t.no_report('empty_body')
    t.end()


@test('splin/add-path-arg-to-fix: no transform: empty_body')
def _(t):
    t.no_transform('empty_body')
    t.end()


@test('splin/add-path-arg-to-fix: no report: no_star')
def _(t):
    t.no_report('no_star')
    t.end()


@test('splin/add-path-arg-to-fix: no transform: no_star')
def _(t):
    t.no_transform('no_star')
    t.end()


@test('splin/add-path-arg-to-fix: no report: attribute')
def _(t):
    t.no_report('attribute')
    t.end()


@test('splin/add-path-arg-to-fix: no transform: attribute')
def _(t):
    t.no_transform('attribute')
    t.end()


@test('splin/add-path-arg-to-fix: no report: bound')
def _(t):
    t.no_report('bound')
    t.end()


@test('splin/add-path-arg-to-fix: no transform: bound')
def _(t):
    t.no_transform('bound')
    t.end()
