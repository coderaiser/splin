from splin.plugins.type_checker import remove_useless_colon as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-colon: report: remove_useless_colon')
def _(t):
    t.report('remove_useless_colon', "Remove useless colon: '+:' -> '+'")
    t.end()


@test('type-checker: remove-useless-colon: transform: remove_useless_colon_transform')
def _(t):
    t.transform('remove_useless_colon_transform')
    t.end()


@test('type-checker: remove-useless-colon: no transform: no_selector')
def _(t):
    t.no_transform('no_selector')
    t.end()


@test(
    'type-checker: remove-useless-colon: no report after transform: remove_useless_colon_transform'
)
def _(t):
    t.no_report_after_transform('remove_useless_colon_transform')
    t.end()
