from splin.plugins.splin import convert_to_no_transform_code as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-to-no-transform-code: transform: convert_to_no_transform_code')
def _(t):
    t.transform('convert_to_no_transform_code')
    t.end()


@test('splin/convert-to-no-transform-code: report: convert_to_no_transform_code')
def _(t):
    t.report('convert_to_no_transform_code', "Use 'no_transform_code()' for the same code")
    t.end()


@test('splin/convert-to-no-transform-code: no report after transform: convert_to_no_transform_code')
def _(t):
    t.no_report_after_transform('convert_to_no_transform_code')
    t.end()


@test('splin/convert-to-no-transform-code: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/convert-to-no-transform-code: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
