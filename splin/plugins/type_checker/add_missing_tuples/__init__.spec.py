from splin.plugins.type_checker import add_missing_tuples as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: add-missing-tuples: report: add_missing_tuples')
def _(t):
    t.report('add_missing_tuples', "Add missing tuple or arrow: '('+', isA)'")
    t.end()


@test('type-checker: add-missing-tuples: transform: function')
def _(t):
    t.transform('function')
    t.end()


@test('type-checker: add-missing-tuples: transform: type')
def _(t):
    t.transform('type')
    t.end()


@test('type-checker: add-missing-tuples: no transform: no_simple')
def _(t):
    t.no_transform('no_simple')
    t.end()


@test('type-checker: add-missing-tuples: no report after transform')
def _(t):
    t.no_report_after_transform('function')
    t.end()
