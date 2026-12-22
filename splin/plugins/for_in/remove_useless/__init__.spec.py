from splin.plugins.for_in import remove_useless as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/remove-useless: report: one')
def _(t):
    t.report('one', ["Avoid useless 'for' over one item", "Avoid useless 'for' over one item"])
    t.end()


@test('for-in/remove-useless: transform: one')
def _(t):
    t.transform('one')
    t.end()


@test('for-in/remove-useless: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/remove-useless: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
