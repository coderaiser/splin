from splin.plugins.tapify import convert_deep_equal_to_equal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-deep-equal-to-equal: report: convert_deep_equal_to_equal')
def _(t):
    t.report('convert_deep_equal_to_equal', 'Use t.equal when you compare with a primitive')
    t.end()


@test('tapify/convert-deep-equal-to-equal: transform: convert_deep_equal_to_equal')
def _(t):
    t.transform('convert_deep_equal_to_equal')
    t.end()


@test('tapify/convert-deep-equal-to-equal: no report: no_convert_deep_equal_to_equal')
def _(t):
    t.no_report('no_convert_deep_equal_to_equal')
    t.end()


@test('tapify/convert-deep-equal-to-equal: no transform: no_convert_deep_equal_to_equal')
def _(t):
    t.no_transform('no_convert_deep_equal_to_equal')
    t.end()
