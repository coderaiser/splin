from splin.plugins.variables import remove_unused as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('variables/remove-unused: report: remove_unused_variables')
def _(t):
    t.report(
        'remove_unused_variables',
        [
            "'count' is defined but never used",
            "'name' is defined but never used",
            "'value' is defined but never used",
        ],
    )
    t.end()


@test('variables/remove-unused: transform: remove_unused_variables')
def _(t):
    t.transform('remove_unused_variables')
    t.end()


@test('variables/remove-unused: transform: only_variable')
def _(t):
    t.transform('only_variable')
    t.end()


@test('variables/remove-unused: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('variables/remove-unused: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('variables/remove-unused: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()


@test('variables/remove-unused: no report: used_in_nested')
def _(t):
    t.no_report('used_in_nested')
    t.end()


@test('variables/remove-unused: no transform: used_in_nested')
def _(t):
    t.no_transform('used_in_nested')
    t.end()


@test('variables/remove-unused: no report: augmented')
def _(t):
    t.no_report('augmented')
    t.end()


@test('variables/remove-unused: no transform: augmented')
def _(t):
    t.no_transform('augmented')
    t.end()


@test('variables/remove-unused: no report: global_variable')
def _(t):
    t.no_report('global_variable')
    t.end()


@test('variables/remove-unused: no transform: global_variable')
def _(t):
    t.no_transform('global_variable')
    t.end()


@test('variables/remove-unused: no report: nonlocal_variable')
def _(t):
    t.no_report('nonlocal_variable')
    t.end()


@test('variables/remove-unused: no transform: nonlocal_variable')
def _(t):
    t.no_transform('nonlocal_variable')
    t.end()


@test('variables/remove-unused: no report: module_level')
def _(t):
    t.no_report('module_level')
    t.end()


@test('variables/remove-unused: no transform: module_level')
def _(t):
    t.no_transform('module_level')
    t.end()


@test('variables/remove-unused: no report: class_body')
def _(t):
    t.no_report('class_body')
    t.end()


@test('variables/remove-unused: no transform: class_body')
def _(t):
    t.no_transform('class_body')
    t.end()


@test('variables/remove-unused: no report: tuple_target')
def _(t):
    t.no_report('tuple_target')
    t.end()


@test('variables/remove-unused: no transform: tuple_target')
def _(t):
    t.no_transform('tuple_target')
    t.end()


@test('variables/remove-unused: no report: chained')
def _(t):
    t.no_report('chained')
    t.end()


@test('variables/remove-unused: no transform: chained')
def _(t):
    t.no_transform('chained')
    t.end()


@test('variables/remove-unused: no report: annotated')
def _(t):
    t.no_report('annotated')
    t.end()


@test('variables/remove-unused: no transform: annotated')
def _(t):
    t.no_transform('annotated')
    t.end()


@test('variables/remove-unused: no report: same_line')
def _(t):
    t.no_report('same_line')
    t.end()


@test('variables/remove-unused: no transform: same_line')
def _(t):
    t.no_transform('same_line')
    t.end()


@test('variables/remove-unused: no report: locals_call')
def _(t):
    t.no_report('locals_call')
    t.end()


@test('variables/remove-unused: no transform: locals_call')
def _(t):
    t.no_transform('locals_call')
    t.end()


@test('variables/remove-unused: no report: underscore')
def _(t):
    t.no_report('underscore')
    t.end()


@test('variables/remove-unused: no transform: underscore')
def _(t):
    t.no_transform('underscore')
    t.end()


@test('variables: remove-unused: report: routes')
def _(t):
    t.report('routes', ["'a' is defined but never used", "'b' is defined but never used"])
    t.end()


@test('variables: remove-unused: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
