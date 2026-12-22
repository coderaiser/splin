from splin.plugins.type_checker import apply_boolean_operator as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: apply-boolean-operator: report: apply_boolean_operator')
def _(t):
    t.report('apply_boolean_operator', "Apply boolean operator: '-: node.a -> +'")
    t.end()


@test('type-checker: apply-boolean-operator: transform: not')
def _(t):
    t.transform('not')
    t.end()


@test('type-checker: apply-boolean-operator: transform: negated')
def _(t):
    t.transform('negated')
    t.end()


@test('type-checker: apply-boolean-operator: transform: no_selector')
def _(t):
    t.transform('no_selector')
    t.end()


@test('type-checker: apply-boolean-operator: no transform: no_function')
def _(t):
    t.no_transform('no_function')
    t.end()


@test('type-checker: apply-boolean-operator: no transform: no_call')
def _(t):
    t.no_transform('no_call')
    t.end()


@test('type-checker: apply-boolean-operator: no transform: no_not_a_sign')
def _(t):
    t.no_transform('no_not_a_sign')
    t.end()


@test('type-checker: apply-boolean-operator: no transform: no_not_a_string')
def _(t):
    t.no_transform('no_not_a_string')
    t.end()


@test('type-checker: apply-boolean-operator: no transform: no_string')
def _(t):
    t.no_transform('no_string')
    t.end()


@test('type-checker: apply-boolean-operator: no report after transform')
def _(t):
    t.no_report_after_transform('not')
    t.end()
