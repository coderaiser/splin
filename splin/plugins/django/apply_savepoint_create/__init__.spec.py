from splin.plugins.django import apply_savepoint_create as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-savepoint-create: report: apply_savepoint_create')
def _(t):
    t.report('apply_savepoint_create', "Use 'savepoint_create()' instead of 'savepoint()'")
    t.end()


@test('django/apply-savepoint-create: transform: apply_savepoint_create')
def _(t):
    t.transform('apply_savepoint_create')
    t.end()


@test('django/apply-savepoint-create: no report after transform: apply_savepoint_create')
def _(t):
    t.no_report_after_transform('apply_savepoint_create')
    t.end()


@test('django/apply-savepoint-create: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-savepoint-create: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
