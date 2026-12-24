from splin.plugins.arguments import remove_duplicate as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('arguments/remove-duplicate: report: remove_duplicate')
def _(t):
    t.report(
        'remove_duplicate',
        [
            "Duplicate argument 'a'",
        ],
    )
    t.end()


@test('arguments/remove-duplicate: transform: remove_duplicate')
def _(t):
    t.transform('remove_duplicate')
    t.end()


@test('arguments/remove-duplicate: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('arguments/remove-duplicate: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
