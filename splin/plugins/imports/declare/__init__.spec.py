from splin.plugins.imports import declare as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('imports/declare: report: declare')
def _(t):
    t.report(
        'declare',
        [
            "Declare 'os', it referenced but not defined",
            "Declare 'Path', it referenced but not defined",
        ],
    )
    t.end()


@test('imports/declare: transform: declare')
def _(t):
    t.transform('declare')
    t.end()


@test('imports/declare: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('imports/declare: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
