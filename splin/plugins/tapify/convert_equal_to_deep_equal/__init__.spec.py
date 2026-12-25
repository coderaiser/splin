from splin.plugins.tapify import convert_equal_to_deep_equal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equal-to-deep-equal: report: convert_equal_to_deep_equal')
def _(t):
    t.report('convert_equal_to_deep_equal', "Use 't.deep_equal()' when comparing Objects an Arrays")
    t.end()


@test('tapify/convert-equal-to-deep-equal: transform: convert_equal_to_deep_equal')
def _(t):
    t.transform('convert_equal_to_deep_equal')
    t.end()


@test('tapify/convert-equal-to-deep-equal: no report: no_convert_equal_to_deep_equal')
def _(t):
    t.no_report('no_convert_equal_to_deep_equal')
    t.end()


@test('tapify/convert-equal-to-deep-equal: no transform: no_convert_equal_to_deep_equal')
def _(t):
    t.no_transform('no_convert_equal_to_deep_equal')
    t.end()


@test('tapify/convert-equal-to-deep-equal: transform: names')
def _(t):
    t.transform('names')
    t.end()


@test('tapify/convert-equal-to-deep-equal: transform: dates')
def _(t):
    t.transform('dates')
    t.end()
