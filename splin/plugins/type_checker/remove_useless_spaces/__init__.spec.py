from splin.plugins.type_checker import remove_useless_spaces as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-spaces: report: remove_useless_spaces')
def _(t):
    t.report('remove_useless_spaces', "Remove useless spaces: '- : -> Name' -> '-: -> Name'")
    t.end()


@test('type-checker: remove-useless-spaces: transform: double')
def _(t):
    t.transform('double')
    t.end()


@test('type-checker: remove-useless-spaces: no transform: no_type')
def _(t):
    t.no_transform('no_type')
    t.end()


@test('type-checker: remove-useless-spaces: no transform: no_clean')
def _(t):
    t.no_transform('no_clean')
    t.end()


@test('type-checker: remove-useless-spaces: no report after transform: double')
def _(t):
    t.no_report_after_transform('double')
    t.end()
