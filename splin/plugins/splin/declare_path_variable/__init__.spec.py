from splin.plugins.splin import declare_path_variable as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/declare-path-variable: report: declare_path_variable')
def _(t):
    t.report(
        'declare_path_variable',
        [
            "Declare 'path' in the arguments",
        ],
    )
    t.end()


@test('splin/declare-path-variable: transform: declare_path_variable')
def _(t):
    t.transform('declare_path_variable')
    t.end()


@test('splin/declare-path-variable: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/declare-path-variable: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
