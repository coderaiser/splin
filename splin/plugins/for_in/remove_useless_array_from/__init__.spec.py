from splin.plugins.for_in import remove_useless_array_from as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/remove-useless-array-from: report: list')
def _(t):
    t.report('list', ["Avoid useless 'list()' in 'for'"])
    t.end()


@test('for-in/remove-useless-array-from: transform: list')
def _(t):
    t.transform('list')
    t.end()


@test('for-in/remove-useless-array-from: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/remove-useless-array-from: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
