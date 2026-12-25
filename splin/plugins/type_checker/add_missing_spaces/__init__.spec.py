from splin.plugins.type_checker import add_missing_spaces as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: add-missing-spaces: report: add_missing_spaces')
def _(t):
    t.report('add_missing_spaces', "Add missing spaces: '-:->Name' -> '-: -> Name'")
    t.end()


@test('type-checker: add-missing-spaces: transform: not')
def _(t):
    t.transform('not')
    t.end()


@test('type-checker: add-missing-spaces: transform: selector')
def _(t):
    t.transform('selector')
    t.end()


@test('type-checker: add-missing-spaces: no transform: no_spaced')
def _(t):
    t.no_transform('no_spaced')
    t.end()


@test('type-checker: add-missing-spaces: no transform: no_type')
def _(t):
    t.no_transform('no_type')
    t.end()


@test('type-checker: add-missing-spaces: no report after transform: not')
def _(t):
    t.no_report_after_transform('not')
    t.end()
