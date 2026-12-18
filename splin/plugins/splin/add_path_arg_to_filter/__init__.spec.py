from splin.plugins.splin import add_path_arg_to_filter as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-path-arg-to-filter: report: add_path_arg_to_filter')
def _(t):
    t.report('add_path_arg_to_filter', "Add 'path' argument to 'filter'")
    t.end()


@test('splin/add-path-arg-to-filter: transform: add_path_arg_to_filter')
def _(t):
    t.transform('add_path_arg_to_filter')
    t.end()


@test('splin/add-path-arg-to-filter: report: lambda')
def _(t):
    t.report('lambda', "Add 'path' argument to 'filter'")
    t.end()


@test('splin/add-path-arg-to-filter: transform: lambda')
def _(t):
    t.transform('lambda')
    t.end()


@test('splin/add-path-arg-to-filter: no report: no_add_path_arg_to_filter')
def _(t):
    t.no_report('no_add_path_arg_to_filter')
    t.end()


@test('splin/add-path-arg-to-filter: no transform: no_add_path_arg_to_filter')
def _(t):
    t.no_transform('no_add_path_arg_to_filter')
    t.end()


@test('splin/add-path-arg-to-filter: report: async')
def _(t):
    t.report('async', "Add 'path' argument to 'filter'")
    t.end()


@test('splin/add-path-arg-to-filter: transform: async')
def _(t):
    t.transform('async')
    t.end()


@test('splin/add-path-arg-to-filter: no report: no_star')
def _(t):
    t.no_report('no_star')
    t.end()


@test('splin/add-path-arg-to-filter: no transform: no_star')
def _(t):
    t.no_transform('no_star')
    t.end()
