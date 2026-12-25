from splin.plugins.variables import remove_useless as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/remove-useless: report: useless')
def _(t):
    t.report('useless', ["Avoid useless variable 'x'", "Avoid useless variable 'a'"])
    t.end()


@test('variables/remove-useless: transform: useless')
def _(t):
    t.transform('useless')
    t.end()


@test('variables/remove-useless: report: comment')
def _(t):
    t.report('comment', "Avoid useless variable 'x'")
    t.end()


@test('variables/remove-useless: transform: comment')
def _(t):
    t.transform('comment')
    t.end()


@test('variables/remove-useless: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('variables/remove-useless: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()


@test('variables: remove-useless: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()


@test('variables/remove-useless: no report: the target is not used')
def _(t):
    t.no_report_code('def a():\n    c = 1\n    d = c\n')
    t.end()


@test('variables/remove-useless: no transform: the value is used twice')
def _(t):
    t.no_transform_code('def a():\n    c = 1\n    d = c\n    print(c, d)\n')
    t.end()
