from splin.plugins.type_checker import convert_if_to_checker as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: convert-if-to-checker: report: convert_if_to_checker')
def _(t):
    t.report('convert_if_to_checker', "Convert 'if' chain of 'isA' to type checker")
    t.end()


@test('type-checker: convert-if-to-checker: transform: types')
def _(t):
    t.transform('types')
    t.end()


@test('type-checker: convert-if-to-checker: transform: function')
def _(t):
    t.transform('function')
    t.end()


@test('type-checker: convert-if-to-checker: transform: comparison')
def _(t):
    t.transform('comparison')
    t.end()


@test('type-checker: convert-if-to-checker: transform: truthy')
def _(t):
    t.transform('truthy')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_no_success')
def _(t):
    t.no_transform('no_no_success')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_or')
def _(t):
    t.no_transform('no_or')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_not_comparison')
def _(t):
    t.no_transform('no_not_comparison')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_other_comparison')
def _(t):
    t.no_transform('no_other_comparison')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_name_comparison')
def _(t):
    t.no_transform('no_name_comparison')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_else')
def _(t):
    t.no_transform('no_else')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_long_body')
def _(t):
    t.no_transform('no_long_body')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_not_bool')
def _(t):
    t.no_transform('no_not_bool')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_not_return')
def _(t):
    t.no_transform('no_not_return')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_bare_return')
def _(t):
    t.no_transform('no_bare_return')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_no_return')
def _(t):
    t.no_transform('no_no_return')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_two_statements')
def _(t):
    t.no_transform('no_two_statements')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_not_if')
def _(t):
    t.no_transform('no_not_if')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_one_statement')
def _(t):
    t.no_transform('no_one_statement')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_decorated')
def _(t):
    t.no_transform('no_decorated')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: no_method')
def _(t):
    t.no_transform('no_method')
    t.end()


@test('type-checker: convert-if-to-checker: no report after transform')
def _(t):
    t.no_report_after_transform('types')
    t.end()


@test('type-checker: convert-if-to-checker: transform: inline')
def _(t):
    t.transform('inline')
    t.end()


@test('type-checker: convert-if-to-checker: transform: isinstance')
def _(t):
    t.transform('isinstance')
    t.end()


@test('type-checker: convert-if-to-checker: no transform: isinstance-tuple')
def _(t):
    t.no_transform('isinstance-tuple')
    t.end()
