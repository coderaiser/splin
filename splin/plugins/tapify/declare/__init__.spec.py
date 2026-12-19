from splin.plugins.tapify import declare as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('tapify: declare: report: declare')
def _(t):
    t.report('declare', "Declare 'test', it referenced but not defined")
    t.end()


@test('tapify: declare: transform: declare')
def _(t):
    t.transform('declare')
    t.end()


@test('tapify: declare: transform: stub')
def _(t):
    t.transform('stub')
    t.end()


@test('tapify: declare: no report: declared')
def _(t):
    t.no_report('declared')
    t.end()


@test('tapify: declare: no transform: declared')
def _(t):
    t.no_transform('declared')
    t.end()
