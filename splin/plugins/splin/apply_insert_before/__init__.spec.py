from splin.plugins.splin import apply_insert_before as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-insert-before: report: insert-before')
def _(t):
    t.report(
        'insert-before', ["Use 'insert_before(path, node)' instead of 'path.insert_before(node)'"]
    )
    t.end()


@test('splin/apply-insert-before: transform: insert-before')
def _(t):
    t.transform('insert-before')
    t.end()


@test('splin/apply-insert-before: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/apply-insert-before: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
