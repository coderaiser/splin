from splin.plugins.type_checker import convert_lambda_to_checker as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: convert-lambda-to-checker: report: convert_lambda_to_checker')
def _(t):
    t.report('convert_lambda_to_checker', "Convert lambda to checker: ('-: node -> !', isA)")
    t.end()


@test('type-checker: convert-lambda-to-checker: transform: not')
def _(t):
    t.transform('not')
    t.end()


@test('type-checker: convert-lambda-to-checker: transform: selector')
def _(t):
    t.transform('selector')
    t.end()


@test('type-checker: convert-lambda-to-checker: transform: self')
def _(t):
    t.transform('self')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_not_lambda')
def _(t):
    t.no_transform('no_not_lambda')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_comparison_sign')
def _(t):
    t.no_transform('no_comparison_sign')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_two_params')
def _(t):
    t.no_transform('no_two_params')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_not_call')
def _(t):
    t.no_transform('no_not_call')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_keyword')
def _(t):
    t.no_transform('no_keyword')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_other_root')
def _(t):
    t.no_transform('no_other_root')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_slice')
def _(t):
    t.no_transform('no_slice')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_string_key')
def _(t):
    t.no_transform('no_string_key')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_method')
def _(t):
    t.no_transform('no_method')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_param_call')
def _(t):
    t.no_transform('no_param_call')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_string')
def _(t):
    t.no_transform('no_string')
    t.end()


@test('type-checker: convert-lambda-to-checker: no report after transform: not')
def _(t):
    t.no_report_after_transform('not')
    t.end()


@test('type-checker: convert-lambda-to-checker: no transform: no_method_result')
def _(t):
    t.no_transform('no_method_result')
    t.end()
