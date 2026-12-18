from splin.plugins.splin import add_path_arg_to_match as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-path-arg-to-match: report: add_path_arg_to_match')
def _(t):
    t.report('add_path_arg_to_match', "Add 'variables' and 'path' arguments")
    t.end()


@test('splin/add-path-arg-to-match: transform: add_path_arg_to_match')
def _(t):
    t.transform('add_path_arg_to_match')
    t.end()


@test('splin/add-path-arg-to-match: report: from_keys')
def _(t):
    t.report('from_keys', "Add 'variables' and 'path' arguments")
    t.end()


@test('splin/add-path-arg-to-match: transform: from_keys')
def _(t):
    t.transform('from_keys')
    t.end()


@test('splin/add-path-arg-to-match: no report: no_add_path_arg_to_match')
def _(t):
    t.no_report('no_add_path_arg_to_match')
    t.end()


@test('splin/add-path-arg-to-match: no transform: no_add_path_arg_to_match')
def _(t):
    t.no_transform('no_add_path_arg_to_match')
    t.end()
