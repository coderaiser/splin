from splin.plugins.type_checker import add_missing_arrow as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: add-missing-arrow: report: add_missing_arrow')
def _(t):
    t.report('add_missing_arrow', "Add missing arrow: '+: Name' -> '+: -> Name'")
    t.end()


@test('type-checker: add-missing-arrow: transform: not')
def _(t):
    t.transform('not')
    t.end()


@test('type-checker: add-missing-arrow: transform: type')
def _(t):
    t.transform('type')
    t.end()


@test('type-checker: add-missing-arrow: no transform: no_selector')
def _(t):
    t.no_transform('no_selector')
    t.end()


@test('type-checker: add-missing-arrow: no transform: no_arrow')
def _(t):
    t.no_transform('no_arrow')
    t.end()


@test('type-checker: add-missing-arrow: no transform: no_not_a_sign')
def _(t):
    t.no_transform('no_not_a_sign')
    t.end()


@test('type-checker: add-missing-arrow: no report after transform: not')
def _(t):
    t.no_report_after_transform('not')
    t.end()
