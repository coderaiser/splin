from splin.plugins.tapify import add_t_end as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test("tapify/add-t-end: report")
def _(t):
    t.report("add_t_end", [rule.report()] * 2)
    t.end()


@test("tapify/add-t-end: transform")
def _(t):
    t.transform("add_t_end")
    t.end()


@test("tapify/add-t-end: no report no_add_t_end")
def _(t):
    t.no_report("no_add_t_end")
    t.end()


@test("tapify/add-t-end: no transform no_add_t_end")
def _(t):
    t.no_transform("no_add_t_end")
    t.end()
