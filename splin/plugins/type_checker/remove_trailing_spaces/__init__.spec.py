from splin.plugins.type_checker import remove_trailing_spaces as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-trailing-spaces: report: remove_trailing_spaces')
def _(t):
    t.report('remove_trailing_spaces', "Avoid trailing spaces: '+: -> Name ' -> '+: -> Name'")
    t.end()


@test('type-checker: remove-trailing-spaces: transform: remove_trailing_spaces_transform')
def _(t):
    t.transform('remove_trailing_spaces_transform')
    t.end()


@test('type-checker: remove-trailing-spaces: no transform: no_type')
def _(t):
    t.no_transform('no_type')
    t.end()


@test(
    'type-checker: remove-trailing-spaces: no report after transform: '
    'remove_trailing_spaces_transform'
)
def _(t):
    t.no_report_after_transform('remove_trailing_spaces_transform')
    t.end()
