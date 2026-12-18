from splin.plugins.tapify import convert_ok_to_match as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-ok-to-match: report: test')
def _(t):
    t.report('test', "Use 't.match()' instead of 't.ok()'")
    t.end()


@test('tapify/convert-ok-to-match: transform: test')
def _(t):
    t.transform('test')
    t.end()


@test('tapify/convert-ok-to-match: transform: compiled')
def _(t):
    t.transform('compiled')
    t.end()


@test('tapify/convert-ok-to-match: no report: no_convert_ok_to_match')
def _(t):
    t.no_report('no_convert_ok_to_match')
    t.end()


@test('tapify/convert-ok-to-match: no transform: no_convert_ok_to_match')
def _(t):
    t.no_transform('no_convert_ok_to_match')
    t.end()
