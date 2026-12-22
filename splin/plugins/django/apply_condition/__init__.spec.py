from splin.plugins.django import apply_condition as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-condition: report: apply_condition')
def _(t):
    t.report('apply_condition', "Use 'condition' instead of 'check'")
    t.end()


@test('django/apply-condition: transform: apply_condition')
def _(t):
    t.transform('apply_condition')
    t.end()


@test('django/apply-condition: no report after transform: apply_condition')
def _(t):
    t.no_report_after_transform('apply_condition')
    t.end()


@test('django/apply-condition: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-condition: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
