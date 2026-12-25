from splin.plugins.tapify import add_args as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/add-args: report: add_args')
def _(t):
    t.report('add_args', "Argument 't' is missing")
    t.end()


@test('tapify/add-args: transform: add_args')
def _(t):
    t.transform('add_args')
    t.end()


@test('tapify/add-args: transform: async_test')
def _(t):
    t.transform('async_test')
    t.end()


@test('tapify/add-args: transform: only')
def _(t):
    t.transform('only')
    t.end()


@test('tapify/add-args: transform: skip')
def _(t):
    t.transform('skip')
    t.end()


@test('tapify/add-args: transform: comments')
def _(t):
    t.transform('comments')
    t.end()


@test('tapify/add-args: no report: upper_scope')
def _(t):
    t.no_report('upper_scope')
    t.end()


@test('tapify/add-args: no report: no_add_args')
def _(t):
    t.no_report('no_add_args')
    t.end()


@test('tapify/add-args: no transform: no_add_args')
def _(t):
    t.no_transform('no_add_args')
    t.end()


@test('tapify/add-args: transform: operators')
def _(t):
    t.transform('operators')
    t.end()


@test('tapify/add-args: no transform: defined_operator')
def _(t):
    t.no_transform('defined_operator')
    t.end()
