from splin.plugins.splin import remove_useless_type_check_declaration as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test(
    'splin/remove-useless-type-check-declaration: transform: remove_useless_type_check_declaration'
)
def _(t):
    t.transform('remove_useless_type_check_declaration')
    t.end()


@test('splin/remove-useless-type-check-declaration: report: remove_useless_type_check_declaration')
def _(t):
    t.report('remove_useless_type_check_declaration', "Use 'isName()' instead of '_is_name()'")
    t.end()


@test(
    'splin/remove-useless-type-check-declaration: no report after transform: '
    'remove_useless_type_check_declaration'
)
def _(t):
    t.no_report_after_transform('remove_useless_type_check_declaration')
    t.end()


@test('splin/remove-useless-type-check-declaration: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/remove-useless-type-check-declaration: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
