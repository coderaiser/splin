from splin.plugins.splin import apply_remove as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Use 'remove(path)' instead of 'path.remove()'"


@test('splin/apply-remove: report: apply_remove')
def _(t):
    t.report('apply_remove', [MESSAGE] * 3)
    t.end()


@test('splin/apply-remove: transform: apply_remove')
def _(t):
    t.transform('apply_remove')
    t.end()


@test('splin/apply-remove: no report: no_apply_remove')
def _(t):
    t.no_report('no_apply_remove')
    t.end()


@test('splin/apply-remove: no transform: no_apply_remove')
def _(t):
    t.no_transform('no_apply_remove')
    t.end()
