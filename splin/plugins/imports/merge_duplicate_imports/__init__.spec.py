from splin.plugins.imports import merge_duplicate_imports as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Merge duplicate imports of '{}'"


@test('imports/merge-duplicate-imports: report: duplicate')
def _(t):
    t.report(
        'duplicate',
        [
            MESSAGE.format('a'),
            MESSAGE.format('a'),
            MESSAGE.format('..x'),
        ],
    )
    t.end()


@test('imports/merge-duplicate-imports: transform: duplicate')
def _(t):
    t.transform('duplicate')
    t.end()


@test('imports/merge-duplicate-imports: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('imports/merge-duplicate-imports: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
