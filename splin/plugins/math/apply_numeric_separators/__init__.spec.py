from splin.plugins.math import apply_numeric_separators as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('math/apply-numeric-separators: report: apply_numeric_separators')
def _(t):
    t.report(
        'apply_numeric_separators',
        [
            "Use '_' as a numeric separator",
            "Use '_' as a numeric separator",
        ],
    )
    t.end()


@test('math/apply-numeric-separators: transform: apply_numeric_separators')
def _(t):
    t.transform('apply_numeric_separators')
    t.end()


@test('math/apply-numeric-separators: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('math/apply-numeric-separators: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
