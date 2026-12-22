from splin.plugins.fastapi import apply_pattern as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('fastapi/apply-pattern: report: apply_pattern')
def _(t):
    t.report('apply_pattern', "Use 'pattern' instead of 'regex'")
    t.end()


@test('fastapi/apply-pattern: transform: apply_pattern')
def _(t):
    t.transform('apply_pattern')
    t.end()


@test('fastapi/apply-pattern: no report after transform: apply_pattern')
def _(t):
    t.no_report_after_transform('apply_pattern')
    t.end()


@test('fastapi/apply-pattern: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('fastapi/apply-pattern: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
