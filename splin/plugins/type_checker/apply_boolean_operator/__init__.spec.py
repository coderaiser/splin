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


@test('type-checker: apply-boolean-operator: no report after transform: not')
def _(t):
    t.no_report_after_transform('not')
    t.end()


@test('type-checker: apply-boolean-operator: transform: a length that is not zero')
def _(t):
    t.transform_code(
        "createTypeChecker([('-: node.body.length', '!=', 0)])\n",
        "createTypeChecker([('-: node.body.length -> +',)])\n",
    )
    t.end()


@test('type-checker: apply-boolean-operator: no transform: not a length')
def _(t):
    t.no_transform_code("createTypeChecker([('-: node.size', '!=', 0)])\n")
    t.end()


@test('type-checker: apply-boolean-operator: no transform: a length with an arrow')
def _(t):
    t.no_transform_code("createTypeChecker([('-: a.length ->', '!=', 0)])\n")
    t.end()


@test('type-checker: apply-boolean-operator: no transform: a length that is not one')
def _(t):
    t.no_transform_code("createTypeChecker([('-: a.length', '!=', 1)])\n")
    t.end()
