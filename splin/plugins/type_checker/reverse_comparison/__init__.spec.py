from splin.plugins.type_checker import reverse_comparison as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: reverse-comparison: report: reverse_comparison')
def _(t):
    t.report('reverse_comparison', 'Reverse comparison')
    t.end()


@test('type-checker: reverse-comparison: transform: reverse_comparison_transform')
def _(t):
    t.transform('reverse_comparison_transform')
    t.end()


@test('type-checker: reverse-comparison: no transform: no_equal')
def _(t):
    t.no_transform('no_equal')
    t.end()


@test('type-checker: reverse-comparison: no transform: no_no_not')
def _(t):
    t.no_transform('no_no_not')
    t.end()


@test('type-checker: reverse-comparison: no transform: no_no_selector')
def _(t):
    t.no_transform('no_no_selector')
    t.end()


@test('type-checker: reverse-comparison: no transform: no_function')
def _(t):
    t.no_transform('no_function')
    t.end()


@test('type-checker: reverse-comparison: no transform: no_not_a_string')
def _(t):
    t.no_transform('no_not_a_string')
    t.end()


@test('type-checker: reverse-comparison: no report after transform: reverse_comparison_transform')
def _(t):
    t.no_report_after_transform('reverse_comparison_transform')
    t.end()
