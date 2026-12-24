from splin.plugins.conditions import convert_comparison_to_boolean as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/convert-comparison-to-boolean: report: convert_comparison_to_boolean')
def _(t):
    t.report(
        'convert_comparison_to_boolean',
        [
            'Use a boolean instead of a comparison of literals',
            'Use a boolean instead of a comparison of literals',
            'Use a boolean instead of a comparison of literals',
        ],
    )
    t.end()


@test('conditions/convert-comparison-to-boolean: transform: convert_comparison_to_boolean')
def _(t):
    t.transform('convert_comparison_to_boolean')
    t.end()


@test('conditions/convert-comparison-to-boolean: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/convert-comparison-to-boolean: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
