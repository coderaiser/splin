from splin.plugins.tapify import apply_dedent as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test("tapify/apply-dedent: report")
def _(t):
    t.report("apply_dedent", [rule.report()])
    t.end()


@test("tapify/apply-dedent: transform")
def _(t):
    t.transform("apply_dedent")
    t.end()


@test("tapify/apply-dedent: no report no_apply_dedent")
def _(t):
    t.no_report("no_apply_dedent")
    t.end()


@test("tapify/apply-dedent: no transform no_apply_dedent")
def _(t):
    t.no_transform("no_apply_dedent")
    t.end()
