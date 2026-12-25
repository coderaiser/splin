from splin.plugins.type_checker import remove_useless_path as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-path: report: remove_useless_path')
def _(t):
    t.report(
        'remove_useless_path',
        "Avoid useless 'path': '+: path.parent -> Call' -> '+: parent -> Call'",
    )
    t.end()


@test('type-checker: remove-useless-path: transform: private')
def _(t):
    t.transform('private')
    t.end()


@test('type-checker: remove-useless-path: transform: not_in_all')
def _(t):
    t.transform('not_in_all')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_public')
def _(t):
    t.no_transform('no_public')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_exported')
def _(t):
    t.no_transform('no_exported')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_unused')
def _(t):
    t.no_transform('no_unused')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_other_argument')
def _(t):
    t.no_transform('no_other_argument')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_no_argument')
def _(t):
    t.no_transform('no_no_argument')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_passed_around')
def _(t):
    t.no_transform('no_passed_around')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_attribute')
def _(t):
    t.no_transform('no_attribute')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_argument')
def _(t):
    t.no_transform('no_argument')
    t.end()


@test('type-checker: remove-useless-path: no report after transform: private')
def _(t):
    t.no_report_after_transform('private')
    t.end()


@test('type-checker: remove-useless-path: no transform: no_one_name')
def _(t):
    t.no_transform('no_one_name')
    t.end()
