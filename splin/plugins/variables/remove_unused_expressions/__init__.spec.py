from splin.plugins.variables import remove_unused_expressions as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/remove-unused-expressions: report: remove_unused_expressions')
def _(t):
    t.report(
        'remove_unused_expressions',
        [
            'Remove unused expression',
            'Remove unused expression',
            'Remove unused expression',
        ],
    )
    t.end()


@test('variables/remove-unused-expressions: transform: remove_unused_expressions')
def _(t):
    t.transform('remove_unused_expressions')
    t.end()


@test('variables/remove-unused-expressions: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('variables/remove-unused-expressions: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('variables: remove-unused-expressions: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()


@test('variables: remove-unused-expressions: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
