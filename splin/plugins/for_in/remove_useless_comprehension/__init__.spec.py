from splin.plugins.for_in import remove_useless_comprehension as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/remove-useless-comprehension: report: remove_useless_comprehension')
def _(t):
    t.report(
        'remove_useless_comprehension',
        [
            'Remove useless comprehension',
            'Remove useless comprehension',
        ],
    )
    t.end()


@test('for-in/remove-useless-comprehension: transform: remove_useless_comprehension')
def _(t):
    t.transform('remove_useless_comprehension')
    t.end()


@test('for-in/remove-useless-comprehension: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/remove-useless-comprehension: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
