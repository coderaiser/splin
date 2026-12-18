from splin.plugins.tapify import apply_assertions_order as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/apply-assertions-order: report: apply_assertions_order')
def _(t):
    t.report(
        'apply_assertions_order', "Use the assertion before the other statements and 't.end()'"
    )
    t.end()


@test('tapify/apply-assertions-order: transform: apply_assertions_order')
def _(t):
    t.transform('apply_assertions_order')
    t.end()


@test('tapify/apply-assertions-order: no report: no_apply_assertions_order')
def _(t):
    t.no_report('no_apply_assertions_order')
    t.end()


@test('tapify/apply-assertions-order: no transform: no_apply_assertions_order')
def _(t):
    t.no_transform('no_apply_assertions_order')
    t.end()
