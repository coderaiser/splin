from splin.plugins.regexp import remove_useless_group as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('regexp/remove-useless-group: report: remove_useless_group')
def _(t):
    t.report(
        'remove_useless_group',
        [
            'Remove a useless group',
        ],
    )
    t.end()


@test('regexp/remove-useless-group: transform: remove_useless_group')
def _(t):
    t.transform('remove_useless_group')
    t.end()


@test('regexp/remove-useless-group: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('regexp/remove-useless-group: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
