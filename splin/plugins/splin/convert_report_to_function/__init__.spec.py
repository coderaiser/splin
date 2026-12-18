from splin.plugins.splin import convert_report_to_function as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-report-to-function: report: convert_report_to_function')
def _(t):
    t.report('convert_report_to_function', "'report' should be a function")
    t.end()


@test('splin/convert-report-to-function: transform: convert_report_to_function')
def _(t):
    t.transform('convert_report_to_function')
    t.end()


@test('splin/convert-report-to-function: no report: no_convert_report_to_function')
def _(t):
    t.no_report('no_convert_report_to_function')
    t.end()


@test('splin/convert-report-to-function: no transform: no_convert_report_to_function')
def _(t):
    t.no_transform('no_convert_report_to_function')
    t.end()


@test('splin/convert-report-to-function: no report: not_string')
def _(t):
    t.no_report('not_string')
    t.end()


@test('splin/convert-report-to-function: no transform: not_string')
def _(t):
    t.no_transform('not_string')
    t.end()
