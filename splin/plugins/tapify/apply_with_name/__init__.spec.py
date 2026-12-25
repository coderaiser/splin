from splin.plugins.tapify import apply_with_name as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/apply-with-name: report: order')
def _(t):
    t.report('order', "'stub().with_name()' should be used")
    t.end()


@test('tapify/apply-with-name: transform: order')
def _(t):
    t.transform('order')
    t.end()


@test('tapify/apply-with-name: no report: named')
def _(t):
    t.no_report('named')
    t.end()
