from splin.plugins.type_checker import apply as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: apply: report: chain')
def _(t):
    t.report('chain', "Apply type checker to 'is_foo'")
    t.end()


@test('type-checker: apply: report: lambda')
def _(t):
    t.report('lambda', "Apply type checker to 'is_entry'")
    t.end()


@test('type-checker: apply: transform: chain')
def _(t):
    t.transform('chain')
    t.end()


@test('type-checker: apply: transform: function')
def _(t):
    t.transform('function')
    t.end()


@test('type-checker: apply: transform: functions')
def _(t):
    t.transform('functions')
    t.end()


@test('type-checker: apply: transform: conditions')
def _(t):
    t.transform('conditions')
    t.end()


@test('type-checker: apply: transform: aliases')
def _(t):
    t.transform('aliases')
    t.end()


@test('type-checker: apply: transform: types')
def _(t):
    t.transform('types')
    t.end()


@test('type-checker: apply: transform: lambda')
def _(t):
    t.transform('lambda')
    t.end()


@test('type-checker: apply: transform: references')
def _(t):
    t.transform('references')
    t.end()


@test('type-checker: apply: no report: skipped')
def _(t):
    t.no_report('skipped')
    t.end()


@test('type-checker: apply: no report after transform: conditions')
def _(t):
    t.no_report_after_transform('conditions')
    t.end()


@test('type-checker: apply: transform: options')
def _(t):
    t.transform('options')
    t.end()


@test('type-checker: apply: no report: no_options')
def _(t):
    t.no_report('no_options')
    t.end()
