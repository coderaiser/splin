from splin.plugins.conditions import remove_duplicate_case as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-duplicate-case: report: remove_duplicate_case')
def _(t):
    t.report(
        'remove_duplicate_case',
        [
            'Remove duplicate case',
            'Remove duplicate case',
        ],
    )
    t.end()


@test('conditions/remove-duplicate-case: transform: remove_duplicate_case')
def _(t):
    t.transform('remove_duplicate_case')
    t.end()


@test('conditions/remove-duplicate-case: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-duplicate-case: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
