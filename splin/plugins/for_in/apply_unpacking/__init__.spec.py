from splin.plugins.for_in import apply_unpacking as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use '{}' instead of the second 'for'"


@test('for-in/apply-unpacking: report: unpacking')
def _(t):
    lists = [MESSAGE.format('*')] * 4
    t.report('unpacking', [*lists, MESSAGE.format('**'), *[MESSAGE.format('*')] * 2])
    t.end()


@test('for-in/apply-unpacking: transform: unpacking')
def _(t):
    t.transform('unpacking')
    t.end()


@test('for-in/apply-unpacking: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-unpacking: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
