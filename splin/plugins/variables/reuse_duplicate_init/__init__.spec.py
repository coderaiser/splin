from splin.plugins.variables import reuse_duplicate_init as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('variables/reuse-duplicate-init: report: reuse')
def _(t):
    t.report('reuse', ["Reuse 'a' instead of the same call"])
    t.end()


@test('variables/reuse-duplicate-init: transform: reuse')
def _(t):
    t.transform('reuse')
    t.end()


@test('variables/reuse-duplicate-init: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('variables/reuse-duplicate-init: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('variables: reuse-duplicate-init: no transform: branch_routes')
def _(t):
    t.no_transform('branch_routes')
    t.end()
