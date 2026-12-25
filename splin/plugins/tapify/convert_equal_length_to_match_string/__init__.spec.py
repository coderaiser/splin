from splin.plugins.tapify import convert_equal_length_to_match_string as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equal-length-to-match-string: report: length')
def _(t):
    t.report('length', "Use 't.match()' instead of 't.equal()'")
    t.end()


@test('tapify/convert-equal-length-to-match-string: transform: length')
def _(t):
    t.transform('length')
    t.end()


@test('tapify/convert-equal-length-to-match-string: no report: other')
def _(t):
    t.no_report('other')
    t.end()


@test('tapify/convert-equal-length-to-match-string: no report: reused')
def _(t):
    t.no_report('reused')
    t.end()


@test('tapify/convert-equal-length-to-match-string: no report: last')
def _(t):
    t.no_report('last')
    t.end()
