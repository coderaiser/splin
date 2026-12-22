from splin.plugins.for_in import remove_useless_variables as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Avoid useless variable '{}' in 'for'"


@test('for-in/remove-useless-variables: report: useless')
def _(t):
    t.report(
        'useless',
        [
            "Avoid useless variable 'a' in 'for'",
            "Avoid useless variable 'item' in 'for'",
            "Avoid useless variable 'pair' in 'for'",
        ],
    )
    t.end()


@test('for-in/remove-useless-variables: transform: useless')
def _(t):
    t.transform('useless')
    t.end()


@test('for-in/remove-useless-variables: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('for-in/remove-useless-variables: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()
