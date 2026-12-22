from splin.plugins.conditions import merge_if_with_else as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/merge-if-with-else: report: merge')
def _(t):
    t.report(
        'merge',
        ["Merge 'if' and 'elif' with the same body", "Merge 'if' and 'elif' with the same body"],
    )
    t.end()


@test('conditions/merge-if-with-else: transform: merge')
def _(t):
    t.transform('merge')
    t.end()


@test('conditions/merge-if-with-else: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/merge-if-with-else: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
