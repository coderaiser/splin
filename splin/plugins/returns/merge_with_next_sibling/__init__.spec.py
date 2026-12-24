from splin.plugins.returns import merge_with_next_sibling as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('returns/merge-with-next-sibling: report: merge_with_next_sibling')
def _(t):
    t.report(
        'merge_with_next_sibling',
        [
            "Merge the 'return' with the next line",
            "Merge the 'return' with the next line",
        ],
    )
    t.end()


@test('returns/merge-with-next-sibling: transform: merge_with_next_sibling')
def _(t):
    t.transform('merge_with_next_sibling')
    t.end()


@test('returns/merge-with-next-sibling: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/merge-with-next-sibling: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
