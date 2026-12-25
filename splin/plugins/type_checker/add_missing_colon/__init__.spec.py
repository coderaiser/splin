from splin.plugins.type_checker import add_missing_colon as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: add-missing-colon: report: add_missing_colon')
def _(t):
    t.report('add_missing_colon', "Add missing colon: '+ -> Name' -> '+: -> Name'")
    t.end()


@test('type-checker: add-missing-colon: transform: add_missing_colon_transform')
def _(t):
    t.transform('add_missing_colon_transform')
    t.end()


@test('type-checker: add-missing-colon: no transform: no_sign_only')
def _(t):
    t.no_transform('no_sign_only')
    t.end()


@test('type-checker: add-missing-colon: no transform: no_another_checker')
def _(t):
    t.no_transform('no_another_checker')
    t.end()


@test('type-checker: add-missing-colon: no report after transform: add_missing_colon_transform')
def _(t):
    t.no_report_after_transform('add_missing_colon_transform')
    t.end()
