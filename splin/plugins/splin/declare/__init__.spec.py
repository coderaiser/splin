from splin.plugins.splin import declare as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('splin: declare: report: declare')
def _(t):
    t.report('declare', "Declare 'compare', it referenced but not defined")
    t.end()


@test('splin: declare: transform: declare')
def _(t):
    t.transform('declare')
    t.end()


@test('splin: declare: no report: bound')
def _(t):
    t.no_report('bound')
    t.end()


@test('splin: declare: no transform: bound')
def _(t):
    t.no_transform('bound')
    t.end()


@test('splin: declare: transform: operators')
def _(t):
    t.transform('operators')
    t.end()
