from splin.plugins.splin import add_push_arg as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/add-push-arg: report: add_push_arg')
def _(t):
    t.report('add_push_arg', "Add 'push' argument to 'traverse'")
    t.end()


@test('splin/add-push-arg: transform: add_push_arg')
def _(t):
    t.transform('add_push_arg')
    t.end()


@test('splin/add-push-arg: report: with_args')
def _(t):
    t.report('with_args', "Add 'push' argument to 'traverse'")
    t.end()


@test('splin/add-push-arg: transform: with_args')
def _(t):
    t.transform('with_args')
    t.end()


@test('splin/add-push-arg: no report: no_add_push_arg')
def _(t):
    t.no_report('no_add_push_arg')
    t.end()


@test('splin/add-push-arg: no transform: no_add_push_arg')
def _(t):
    t.no_transform('no_add_push_arg')
    t.end()


@test('splin/add-push-arg: no report: unused')
def _(t):
    t.no_report('unused')
    t.end()


@test('splin/add-push-arg: no transform: unused')
def _(t):
    t.no_transform('unused')
    t.end()


@test('splin/add-push-arg: no report: positional')
def _(t):
    t.no_report('positional')
    t.end()


@test('splin/add-push-arg: no transform: positional')
def _(t):
    t.no_transform('positional')
    t.end()


@test('splin/add-push-arg: no report: attribute')
def _(t):
    t.no_report('attribute')
    t.end()


@test('splin/add-push-arg: no transform: attribute')
def _(t):
    t.no_transform('attribute')
    t.end()
