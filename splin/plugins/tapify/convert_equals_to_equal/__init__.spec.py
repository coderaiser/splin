from splin.plugins.tapify import convert_equals_to_equal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equals-to-equal: report: convert_equals_to_equal')
def _(t):
    t.report('convert_equals_to_equal', "Use 't.equal()' instead of 't.equals()'")
    t.end()


@test('tapify/convert-equals-to-equal: transform: convert_equals_to_equal')
def _(t):
    t.transform('convert_equals_to_equal')
    t.end()


@test('tapify/convert-equals-to-equal: no report: no_convert_equals_to_equal')
def _(t):
    t.no_report('no_convert_equals_to_equal')
    t.end()


@test('tapify/convert-equals-to-equal: no transform: no_convert_equals_to_equal')
def _(t):
    t.no_transform('no_convert_equals_to_equal')
    t.end()
