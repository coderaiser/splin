from splin.plugins.literals import remove_duplicate_elements as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('literals/remove-duplicate-elements: report: remove_duplicate_elements')
def _(t):
    t.report(
        'remove_duplicate_elements',
        [
            'Duplicate element 1 in a set',
            "Duplicate element 'x' in a set",
        ],
    )
    t.end()


@test('literals/remove-duplicate-elements: transform: remove_duplicate_elements')
def _(t):
    t.transform('remove_duplicate_elements')
    t.end()


@test('literals/remove-duplicate-elements: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('literals/remove-duplicate-elements: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
