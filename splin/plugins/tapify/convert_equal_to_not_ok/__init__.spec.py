from splin.plugins.tapify import convert_equal_to_not_ok as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equal-to-not-ok: report: convert_equal_to_not_ok')
def _(t):
    t.report(
        'convert_equal_to_not_ok',
        'Use t.not_ok when you compare with None, False or an empty string',
    )
    t.end()


@test('tapify/convert-equal-to-not-ok: transform: convert_equal_to_not_ok')
def _(t):
    t.transform('convert_equal_to_not_ok')
    t.end()


@test('tapify/convert-equal-to-not-ok: no report: no_convert_equal_to_not_ok')
def _(t):
    t.no_report('no_convert_equal_to_not_ok')
    t.end()


@test('tapify/convert-equal-to-not-ok: no transform: no_convert_equal_to_not_ok')
def _(t):
    t.no_transform('no_convert_equal_to_not_ok')
    t.end()
