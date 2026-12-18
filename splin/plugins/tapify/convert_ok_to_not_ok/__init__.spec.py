from splin.plugins.tapify import convert_ok_to_not_ok as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-ok-to-not-ok: report: convert_ok_to_not_ok')
def _(t):
    t.report('convert_ok_to_not_ok', 'Use t.not_ok when you check a negation')
    t.end()


@test('tapify/convert-ok-to-not-ok: transform: convert_ok_to_not_ok')
def _(t):
    t.transform('convert_ok_to_not_ok')
    t.end()


@test('tapify/convert-ok-to-not-ok: no report: no_convert_ok_to_not_ok')
def _(t):
    t.no_report('no_convert_ok_to_not_ok')
    t.end()


@test('tapify/convert-ok-to-not-ok: no transform: no_convert_ok_to_not_ok')
def _(t):
    t.no_transform('no_convert_ok_to_not_ok')
    t.end()
