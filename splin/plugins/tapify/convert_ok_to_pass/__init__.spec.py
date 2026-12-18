from splin.plugins.tapify import convert_ok_to_pass as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-ok-to-pass: report: convert_ok_to_pass')
def _(t):
    t.report('convert_ok_to_pass', "Use 't.pass_()' instead of 't.ok()'")
    t.end()


@test('tapify/convert-ok-to-pass: transform: convert_ok_to_pass')
def _(t):
    t.transform('convert_ok_to_pass')
    t.end()


@test('tapify/convert-ok-to-pass: no report: not_test')
def _(t):
    t.no_report('not_test')
    t.end()


@test('tapify/convert-ok-to-pass: no transform: not_test')
def _(t):
    t.no_transform('not_test')
    t.end()
