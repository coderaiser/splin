from splin.plugins import remove_unused_variables as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('remove-unused-variables: report: remove_unused_variables')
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


@test('remove-unused-variables: transform: remove_unused_variables')
def _(t):
    t.transform('remove_unused_variables')
    t.end()


@test('remove-unused-variables: transform: only_variable')
def _(t):
    t.transform('only_variable')
    t.end()


@test('remove-unused-variables: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('remove-unused-variables: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('remove-unused-variables: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()


@test('remove-unused-variables: no report: used_in_nested')
def _(t):
    t.no_report('used_in_nested')
    t.end()


@test('remove-unused-variables: no transform: used_in_nested')
def _(t):
    t.no_transform('used_in_nested')
    t.end()


@test('remove-unused-variables: no report: augmented')
def _(t):
    t.no_report('augmented')
    t.end()


@test('remove-unused-variables: no transform: augmented')
def _(t):
    t.no_transform('augmented')
    t.end()


@test('remove-unused-variables: no report: global_variable')
def _(t):
    t.no_report('global_variable')
    t.end()


@test('remove-unused-variables: no transform: global_variable')
def _(t):
    t.no_transform('global_variable')
    t.end()


@test('remove-unused-variables: no report: nonlocal_variable')
def _(t):
    t.no_report('nonlocal_variable')
    t.end()


@test('remove-unused-variables: no transform: nonlocal_variable')
def _(t):
    t.no_transform('nonlocal_variable')
    t.end()


@test('remove-unused-variables: no report: module_level')
def _(t):
    t.no_report('module_level')
    t.end()


@test('remove-unused-variables: no transform: module_level')
def _(t):
    t.no_transform('module_level')
    t.end()


@test('remove-unused-variables: no report: class_body')
def _(t):
    t.no_report('class_body')
    t.end()


@test('remove-unused-variables: no transform: class_body')
def _(t):
    t.no_transform('class_body')
    t.end()


@test('remove-unused-variables: no report: tuple_target')
def _(t):
    t.no_report('tuple_target')
    t.end()


@test('remove-unused-variables: no transform: tuple_target')
def _(t):
    t.no_transform('tuple_target')
    t.end()


@test('remove-unused-variables: no report: chained')
def _(t):
    t.no_report('chained')
    t.end()


@test('remove-unused-variables: no transform: chained')
def _(t):
    t.no_transform('chained')
    t.end()


@test('remove-unused-variables: no report: annotated')
def _(t):
    t.no_report('annotated')
    t.end()


@test('remove-unused-variables: no transform: annotated')
def _(t):
    t.no_transform('annotated')
    t.end()


@test('remove-unused-variables: no report: same_line')
def _(t):
    t.no_report('same_line')
    t.end()


@test('remove-unused-variables: no transform: same_line')
def _(t):
    t.no_transform('same_line')
    t.end()


@test('remove-unused-variables: no report: locals_call')
def _(t):
    t.no_report('locals_call')
    t.end()


@test('remove-unused-variables: no transform: locals_call')
def _(t):
    t.no_transform('locals_call')
    t.end()


@test('remove-unused-variables: no report: underscore')
def _(t):
    t.no_report('underscore')
    t.end()


@test('remove-unused-variables: no transform: underscore')
def _(t):
    t.no_transform('underscore')
    t.end()
