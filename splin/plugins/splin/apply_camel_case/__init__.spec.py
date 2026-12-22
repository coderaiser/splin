from splin.plugins.splin import apply_camel_case as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-camel-case: report: apply_camel_case')
def _(t):
    t.report('apply_camel_case', 'Use camelCase checkers of splin.types')
    t.end()


@test('splin/apply-camel-case: transform: apply_camel_case')
def _(t):
    t.transform('apply_camel_case')
    t.end()


@test('splin/apply-camel-case: no report after transform: apply_camel_case')
def _(t):
    t.no_report_after_transform('apply_camel_case')
    t.end()


@test('splin/apply-camel-case: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/apply-camel-case: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
