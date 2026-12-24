from splin.plugins.logical_expressions import simplify as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('logical-expressions/simplify: report: simplify')
def _(t):
    t.report(
        'simplify',
        [
            'Simplify the logical expression',
            'Simplify the logical expression',
            'Simplify the logical expression',
        ],
    )
    t.end()


@test('logical-expressions/simplify: transform: simplify')
def _(t):
    t.transform('simplify')
    t.end()


@test('logical-expressions/simplify: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('logical-expressions/simplify: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
