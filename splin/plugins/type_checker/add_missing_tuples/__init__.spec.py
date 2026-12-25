from splin.plugins.type_checker import add_missing_tuples as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: add-missing-tuples: report: add_missing_tuples')
def _(t):
    t.report('add_missing_tuples', "Add missing tuple around: '+: -> Name'")
    t.end()


@test('type-checker: add-missing-tuples: transform: function')
def _(t):
    t.transform('function')
    t.end()


@test('type-checker: add-missing-tuples: no transform: consistent')
def _(t):
    t.no_transform('consistent')
    t.end()


@test('type-checker: add-missing-tuples: no report after transform: function')
def _(t):
    t.no_report_after_transform('function')
    t.end()


@test('type-checker: add-missing-tuples: transform: placeholder')
def _(t):
    t.transform('placeholder')
    t.end()


@test('type-checker: add-missing-tuples: report: attribute')
def _(t):
    t.report(
        'attribute',
        ["Add missing tuple around: '+: -> Name'", "Add missing tuple around: 'checks.isA'"],
    )
    t.end()


@test('type-checker: add-missing-tuples: transform: attribute')
def _(t):
    t.transform('attribute')
    t.end()


@test('type-checker: add-missing-tuples: transform: tuple_and_function')
def _(t):
    t.transform('tuple_and_function')
    t.end()
