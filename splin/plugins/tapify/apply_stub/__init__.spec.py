from splin.plugins.tapify import apply_stub as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/apply-stub: report: empty')
def _(t):
    t.report('empty', "Use 'stub()' instead of creating a function")
    t.end()


@test('tapify/apply-stub: transform: empty')
def _(t):
    t.transform('empty')
    t.end()


@test('tapify/apply-stub: no report: param')
def _(t):
    t.no_report('param')
    t.end()


@test('tapify/apply-stub: no report: outside')
def _(t):
    t.no_report('outside')
    t.end()


@test('tapify/apply-stub: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('tapify/apply-stub: no report: body')
def _(t):
    t.no_report('body')
    t.end()


@test('tapify/apply-stub: no report: method')
def _(t):
    t.no_report('method')
    t.end()
