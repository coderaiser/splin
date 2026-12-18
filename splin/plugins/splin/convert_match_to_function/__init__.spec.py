from splin.plugins.splin import convert_match_to_function as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-match-to-function: report: convert_match_to_function')
def _(t):
    t.report('convert_match_to_function', "'match' should be a function")
    t.end()


@test('splin/convert-match-to-function: transform: convert_match_to_function')
def _(t):
    t.transform('convert_match_to_function')
    t.end()


@test('splin/convert-match-to-function: no report: no_convert_match_to_function')
def _(t):
    t.no_report('no_convert_match_to_function')
    t.end()


@test('splin/convert-match-to-function: no transform: no_convert_match_to_function')
def _(t):
    t.no_transform('no_convert_match_to_function')
    t.end()
