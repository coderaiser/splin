from splin.plugins.type_checker import merge_tuples as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: merge-tuples: report: merge_tuples')
def _(t):
    t.report('merge_tuples', "Merge tuple of type checker: '+: -> !Name'")
    t.end()


@test('type-checker: merge-tuples: transform: merge_tuples_transform')
def _(t):
    t.transform('merge_tuples_transform')
    t.end()


@test('type-checker: merge-tuples: transform: no_selector')
def _(t):
    t.transform('no_selector')
    t.end()


@test('type-checker: merge-tuples: no transform: no_unknown')
def _(t):
    t.no_transform('no_unknown')
    t.end()


@test('type-checker: merge-tuples: no transform: no_function')
def _(t):
    t.no_transform('no_function')
    t.end()


@test('type-checker: merge-tuples: no transform: no_string')
def _(t):
    t.no_transform('no_string')
    t.end()


@test('type-checker: merge-tuples: no transform: no_not_a_sign')
def _(t):
    t.no_transform('no_not_a_sign')
    t.end()


@test('type-checker: merge-tuples: no transform: no_not_a_string')
def _(t):
    t.no_transform('no_not_a_string')
    t.end()


@test('type-checker: merge-tuples: no report after transform: merge_tuples_transform')
def _(t):
    t.no_report_after_transform('merge_tuples_transform')
    t.end()


@test('type-checker: merge-tuples: transform: bool')
def _(t):
    t.transform_code(
        "createTypeChecker([('-: a -> !', bool)])\n",
        "createTypeChecker([('-: a -> -',)])\n",
    )
    t.end()
