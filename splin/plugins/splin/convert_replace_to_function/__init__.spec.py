from splin.plugins.splin import convert_replace_to_function as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-replace-to-function: report: convert_replace_to_function')
def _(t):
    t.report('convert_replace_to_function', "'replace' should be a function")
    t.end()


@test('splin/convert-replace-to-function: transform: convert_replace_to_function')
def _(t):
    t.transform('convert_replace_to_function')
    t.end()


@test('splin/convert-replace-to-function: no report: no_convert_replace_to_function')
def _(t):
    t.no_report('no_convert_replace_to_function')
    t.end()


@test('splin/convert-replace-to-function: no transform: no_convert_replace_to_function')
def _(t):
    t.no_transform('no_convert_replace_to_function')
    t.end()
