from splin.plugins.django import apply_boolean_field as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-boolean-field: report: apply_boolean_field')
def _(t):
    t.report('apply_boolean_field', "Use 'BooleanField(null=True)' instead of 'NullBooleanField()'")
    t.end()


@test('django/apply-boolean-field: transform: apply_boolean_field')
def _(t):
    t.transform('apply_boolean_field')
    t.end()


@test('django/apply-boolean-field: no report after transform: apply_boolean_field')
def _(t):
    t.no_report_after_transform('apply_boolean_field')
    t.end()


@test('django/apply-boolean-field: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-boolean-field: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('django/apply-boolean-field: transform: null is set')
def _(t):
    source = 'from django.db import models\n\nmodels.NullBooleanField(null=True)\n'
    output = 'from django.db import models\n\nmodels.BooleanField(null=True)\n'
    t.transform_code(source, output)
    t.end()
