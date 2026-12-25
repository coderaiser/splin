from splin.plugins.tapify import convert_ok_to_called_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-ok-to-called-with: report: convert_ok_to_called_with')
def _(t):
    t.report('convert_ok_to_called_with', "Use a stub operator instead of 't.ok()'")
    t.end()


@test('tapify/convert-ok-to-called-with: transform: convert_ok_to_called_with')
def _(t):
    t.transform('convert_ok_to_called_with')
    t.end()


@test('tapify/convert-ok-to-called-with: no report: no_convert_ok_to_called_with')
def _(t):
    t.no_report('no_convert_ok_to_called_with')
    t.end()


@test('tapify/convert-ok-to-called-with: no transform: no_convert_ok_to_called_with')
def _(t):
    t.no_transform('no_convert_ok_to_called_with')
    t.end()


@test('tapify/convert-ok-to-called-with: transform: couple')
def _(t):
    t.transform('couple')
    t.end()
