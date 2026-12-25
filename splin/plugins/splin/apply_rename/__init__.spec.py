from splin.plugins.splin import apply_rename as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-rename: report: scope')
def _(t):
    t.report('scope', "Use 'rename(path, old, new)' instead of 'path.scope.rename(old, new)'")
    t.end()


@test('splin/apply-rename: transform: scope')
def _(t):
    t.transform('scope')
    t.end()
