from splin.plugins.splin import add_path_arg_to_visitors as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-path-arg-to-visitors: report: add_path_arg_to_visitors')
def _(t):
    t.report('add_path_arg_to_visitors', "Add 'path' argument to 'traverse' visitors")
    t.end()


@test('splin/add-path-arg-to-visitors: transform: add_path_arg_to_visitors')
def _(t):
    t.transform('add_path_arg_to_visitors')
    t.end()


@test('splin/add-path-arg-to-visitors: report: from_keys')
def _(t):
    t.report('from_keys', "Add 'path' argument to 'traverse' visitors")
    t.end()


@test('splin/add-path-arg-to-visitors: transform: from_keys')
def _(t):
    t.transform('from_keys')
    t.end()


@test('splin/add-path-arg-to-visitors: report: nested_def')
def _(t):
    t.report('nested_def', "Add 'path' argument to 'traverse' visitors")
    t.end()


@test('splin/add-path-arg-to-visitors: transform: nested_def')
def _(t):
    t.transform('nested_def')
    t.end()


@test('splin/add-path-arg-to-visitors: no report: no_add_path_arg_to_visitors')
def _(t):
    t.no_report('no_add_path_arg_to_visitors')
    t.end()


@test('splin/add-path-arg-to-visitors: no transform: no_add_path_arg_to_visitors')
def _(t):
    t.no_transform('no_add_path_arg_to_visitors')
    t.end()


@test('splin/add-path-arg-to-visitors: no report: no_star')
def _(t):
    t.no_report('no_star')
    t.end()


@test('splin/add-path-arg-to-visitors: no transform: no_star')
def _(t):
    t.no_transform('no_star')
    t.end()
