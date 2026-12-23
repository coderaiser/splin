from splin.plugins.conditions import remove_empty as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-empty: report: remove_empty')
def _(t):
    t.report(
        'remove_empty',
        [
            'Remove empty condition',
            'Remove empty condition',
        ],
    )
    t.end()


@test('conditions/remove-empty: transform: remove_empty')
def _(t):
    t.transform('remove_empty')
    t.end()


@test('conditions/remove-empty: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-empty: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: remove-empty: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
