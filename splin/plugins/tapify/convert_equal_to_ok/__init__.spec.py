from splin.plugins.tapify import convert_equal_to_ok as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equal-to-ok: report: convert_equal_to_ok')
def _(t):
    t.report('convert_equal_to_ok', 'Use t.ok when you compare with True')
    t.end()


@test('tapify/convert-equal-to-ok: transform: convert_equal_to_ok')
def _(t):
    t.transform('convert_equal_to_ok')
    t.end()


@test('tapify/convert-equal-to-ok: no report: no_convert_equal_to_ok')
def _(t):
    t.no_report('no_convert_equal_to_ok')
    t.end()


@test('tapify/convert-equal-to-ok: no transform: no_convert_equal_to_ok')
def _(t):
    t.no_transform('no_convert_equal_to_ok')
    t.end()
