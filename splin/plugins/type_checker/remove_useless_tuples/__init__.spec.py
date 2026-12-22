from splin.plugins.type_checker import remove_useless_tuples as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-tuples: report: remove_useless_tuples')
def _(t):
    t.report('remove_useless_tuples', "Remove useless tuple from: '+: -> Name'")
    t.end()


@test('type-checker: remove-useless-tuples: transform: remove_useless_tuples')
def _(t):
    t.transform('remove_useless_tuples')
    t.end()


@test('type-checker: remove-useless-tuples: no transform: no_type')
def _(t):
    t.no_transform('no_type')
    t.end()


@test('type-checker: remove-useless-tuples: no transform: no_pair')
def _(t):
    t.no_transform('no_pair')
    t.end()


@test('type-checker: remove-useless-tuples: no transform: no_function')
def _(t):
    t.no_transform('no_function')
    t.end()


@test('type-checker: remove-useless-tuples: no report after transform')
def _(t):
    t.no_report_after_transform('remove_useless_tuples')
    t.end()
