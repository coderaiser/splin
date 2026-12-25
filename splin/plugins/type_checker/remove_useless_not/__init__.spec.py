from splin.plugins.type_checker import remove_useless_not as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-not: report: remove_useless_not')
def _(t):
    t.report('remove_useless_not', "Avoid useless '!': '-: -> !+' -> '-: -> -'")
    t.end()


@test('type-checker: remove-useless-not: transform: remove_useless_not_transform')
def _(t):
    t.transform('remove_useless_not_transform')
    t.end()


@test('type-checker: remove-useless-not: no transform: no_type')
def _(t):
    t.no_transform('no_type')
    t.end()


@test('type-checker: remove-useless-not: no report after transform: remove_useless_not_transform')
def _(t):
    t.no_report_after_transform('remove_useless_not_transform')
    t.end()
