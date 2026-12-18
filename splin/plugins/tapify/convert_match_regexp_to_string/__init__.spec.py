from splin.plugins.tapify import convert_match_regexp_to_string as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-match-regexp-to-string: report: regexp')
def _(t):
    t.report('regexp', 't.match should be used with string pattern')
    t.end()


@test('tapify/convert-match-regexp-to-string: transform: regexp')
def _(t):
    t.transform('regexp')
    t.end()


@test('tapify/convert-match-regexp-to-string: transform: not_match')
def _(t):
    t.transform('not_match')
    t.end()


@test('tapify/convert-match-regexp-to-string: no report: not_simple')
def _(t):
    t.no_report('not_simple')
    t.end()


@test('tapify/convert-match-regexp-to-string: no transform: not_simple')
def _(t):
    t.no_transform('not_simple')
    t.end()
