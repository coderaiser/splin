from splin.plugins.type_checker import remove_useless_arrow as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: remove-useless-arrow: report: remove_useless_arrow')
def _(t):
    t.report(
        'remove_useless_arrow',
        "Remove useless arrow: '+: parent -> -> Call' -> '+: parent -> Call'",
    )
    t.end()


@test('type-checker: remove-useless-arrow: transform: comparison')
def _(t):
    t.transform('comparison')
    t.end()


@test('type-checker: remove-useless-arrow: no transform: no_function')
def _(t):
    t.no_transform('no_function')
    t.end()


@test('type-checker: remove-useless-arrow: no transform: no_name')
def _(t):
    t.no_transform('no_name')
    t.end()


@test('type-checker: remove-useless-arrow: no report after transform: comparison')
def _(t):
    t.no_report_after_transform('comparison')
    t.end()


@test('type-checker: remove-useless-arrow: transform: one_tuple')
def _(t):
    t.transform('one_tuple')
    t.end()


@test('type-checker: remove-useless-arrow: transform: infix')
def _(t):
    t.transform('infix')
    t.end()


@test('type_checker/remove-useless-arrow: no transform: negated')
def _(t):
    t.no_transform('negated')
    t.end()
