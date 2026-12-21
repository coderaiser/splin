from splin.plugins.splin import apply_insert_after as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Use 'insert_after(path, node)' instead of 'path.insert_after(node)'"


@test('splin/apply-insert-after: report: apply_insert_after')
def _(t):
    t.report('apply_insert_after', [MESSAGE] * 2)
    t.end()


@test('splin/apply-insert-after: transform: apply_insert_after')
def _(t):
    t.transform('apply_insert_after')
    t.end()


@test('splin/apply-insert-after: no report: no_apply_insert_after')
def _(t):
    t.no_report('no_apply_insert_after')
    t.end()


@test('splin/apply-insert-after: no transform: no_apply_insert_after')
def _(t):
    t.no_transform('no_apply_insert_after')
    t.end()
