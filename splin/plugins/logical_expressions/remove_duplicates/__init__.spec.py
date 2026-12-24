from splin.plugins.logical_expressions import remove_duplicates as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('logical-expressions/remove-duplicates: report: remove_duplicates')
def _(t):
    t.report(
        'remove_duplicates',
        [
            'Remove the duplicate operand',
            'Remove the duplicate operand',
        ],
    )
    t.end()


@test('logical-expressions/remove-duplicates: transform: remove_duplicates')
def _(t):
    t.transform('remove_duplicates')
    t.end()


@test('logical-expressions/remove-duplicates: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('logical-expressions/remove-duplicates: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
