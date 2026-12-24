from splin.plugins.returns import convert_from_break as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('returns/convert-from-break: report: convert_from_break')
def _(t):
    t.report(
        'convert_from_break',
        [
            "Use 'return' instead of 'break' outside of a loop",
        ],
    )
    t.end()


@test('returns/convert-from-break: transform: convert_from_break')
def _(t):
    t.transform('convert_from_break')
    t.end()


@test('returns/convert-from-break: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/convert-from-break: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
