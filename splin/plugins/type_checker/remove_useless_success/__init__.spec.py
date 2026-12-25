from splin.plugins.type_checker import remove_useless_success as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-success: report: remove_useless_success')
def _(t):
    t.report('remove_useless_success', "Remove useless success: invert '-: -> !Name'")
    t.end()


@test('type-checker: remove-useless-success: transform: type')
def _(t):
    t.transform('type')
    t.end()


@test('type-checker: remove-useless-success: transform: positive')
def _(t):
    t.transform('positive')
    t.end()


@test('type-checker: remove-useless-success: transform: boolean')
def _(t):
    t.transform('boolean')
    t.end()


@test('type-checker: remove-useless-success: transform: comparison')
def _(t):
    t.transform('comparison')
    t.end()


@test('type-checker: remove-useless-success: transform: function')
def _(t):
    t.transform('function')
    t.end()


@test('type-checker: remove-useless-success: transform: no_arrow')
def _(t):
    t.transform('no_arrow')
    t.end()


@test('type-checker: remove-useless-success: transform: no_selector')
def _(t):
    t.transform('no_selector')
    t.end()


@test('type-checker: remove-useless-success: transform: no_selector_not')
def _(t):
    t.transform('no_selector_not')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_one_rule')
def _(t):
    t.no_transform('no_one_rule')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_success_fail')
def _(t):
    t.no_transform('no_success_fail')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_unknown_comparison')
def _(t):
    t.no_transform('no_unknown_comparison')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_not_a_sign')
def _(t):
    t.no_transform('no_not_a_sign')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_selector_only')
def _(t):
    t.no_transform('no_selector_only')
    t.end()


@test('type-checker: remove-useless-success: no transform: no_not_last')
def _(t):
    t.no_transform('no_not_last')
    t.end()


@test('type-checker: remove-useless-success: no report after transform: type')
def _(t):
    t.no_report_after_transform('type')
    t.end()


@test('type-checker: remove-useless-success: transform: one_tuple')
def _(t):
    t.transform('one_tuple')
    t.end()


@test('type-checker: remove-useless-success: no transform: two string checks')
def _(t):
    t.no_transform_code("createTypeChecker([('-: -> !A', '-: -> !B'), '+ -> +'])\n")
    t.end()
