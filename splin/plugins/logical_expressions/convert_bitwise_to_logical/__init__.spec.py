from splin.plugins.logical_expressions import convert_bitwise_to_logical as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('logical-expressions/convert-bitwise-to-logical: report: convert_bitwise_to_logical')
def _(t):
    t.report(
        'convert_bitwise_to_logical',
        [
            'Use a logical operator instead of a bitwise one',
            'Use a logical operator instead of a bitwise one',
        ],
    )
    t.end()


@test('logical-expressions/convert-bitwise-to-logical: transform: convert_bitwise_to_logical')
def _(t):
    t.transform('convert_bitwise_to_logical')
    t.end()


@test('logical-expressions/convert-bitwise-to-logical: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('logical-expressions/convert-bitwise-to-logical: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
