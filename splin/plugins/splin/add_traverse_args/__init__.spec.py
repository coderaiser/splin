from splin.plugins.splin import add_traverse_args as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-traverse-args: report: push')
def _(t):
    t.report('push', "Add missing argument to 'traverse'")
    t.end()


@test('splin/add-traverse-args: transform: push')
def _(t):
    t.transform('push')
    t.end()


@test('splin/add-traverse-args: transform: couple')
def _(t):
    t.transform('couple')
    t.end()


@test('splin/add-traverse-args: transform: add_store')
def _(t):
    t.transform('add_store')
    t.end()


@test('splin/add-traverse-args: transform: add_path_store')
def _(t):
    t.transform('add_path_store')
    t.end()


@test('splin/add-traverse-args: transform: add_list_store')
def _(t):
    t.transform('add_list_store')
    t.end()


@test('splin/add-traverse-args: transform: add_options')
def _(t):
    t.transform('add_options')
    t.end()


@test('splin/add-traverse-args: no report: options_declared_upper')
def _(t):
    t.no_report('options_declared_upper')
    t.end()


@test('splin/add-traverse-args: no transform: options_declared_upper')
def _(t):
    t.no_transform('options_declared_upper')
    t.end()


@test('splin/add-traverse-args: no report: exists')
def _(t):
    t.no_report('exists')
    t.end()


@test('splin/add-traverse-args: no transform: exists')
def _(t):
    t.no_transform('exists')
    t.end()


@test('splin/add-traverse-args: no report: positional')
def _(t):
    t.no_report('positional')
    t.end()


@test('splin/add-traverse-args: no transform: positional')
def _(t):
    t.no_transform('positional')
    t.end()


@test('splin/add-traverse-args: no report: attribute')
def _(t):
    t.no_report('attribute')
    t.end()


@test('splin/add-traverse-args: no transform: attribute')
def _(t):
    t.no_transform('attribute')
    t.end()


@test('splin/add-traverse-args: no report: no_add_traverse_args')
def _(t):
    t.no_report('no_add_traverse_args')
    t.end()


@test('splin/add-traverse-args: no transform: no_add_traverse_args')
def _(t):
    t.no_transform('no_add_traverse_args')
    t.end()
