from splin.plugins.conditions import convert_equal_to_strict_equal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/convert-equal-to-strict-equal: report: none')
def _(t):
    t.report(
        'none',
        [
            "Use 'is' to compare with 'None'",
            "Use 'is' to compare with 'None'",
            "Use 'is' to compare with 'None'",
        ],
    )
    t.end()


@test('conditions/convert-equal-to-strict-equal: transform: none')
def _(t):
    t.transform('none')
    t.end()


@test('conditions/convert-equal-to-strict-equal: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/convert-equal-to-strict-equal: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
