from splin.plugins.variables import remove_useless_append as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/remove-useless-append: report: remove_useless_append')
def _(t):
    t.report(
        'remove_useless_append',
        [
            "Nothing reads 'a', remove 'append()'",
            "Nothing reads 'a', remove 'append()'",
        ],
    )
    t.end()


@test('variables/remove-useless-append: transform: remove_useless_append')
def _(t):
    t.transform('remove_useless_append')
    t.end()


@test('variables/remove-useless-append: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('variables/remove-useless-append: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
