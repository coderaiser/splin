from splin.plugins.variables import remove_useless_duplicate as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/remove-useless-duplicate: report: itself')
def _(t):
    t.report(
        'itself',
        [
            'Remove useless assignment of a variable to itself',
            'Remove useless assignment of a variable to itself',
        ],
    )
    t.end()


@test('variables/remove-useless-duplicate: transform: itself')
def _(t):
    t.transform('itself')
    t.end()


@test('variables/remove-useless-duplicate: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('variables/remove-useless-duplicate: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
