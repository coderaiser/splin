from splin.plugins.django import apply_aggregates as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-aggregates: report: apply_aggregates')
def _(t):
    t.report('apply_aggregates', "Import the aggregate from 'django.db.models'")
    t.end()


@test('django/apply-aggregates: transform: apply_aggregates')
def _(t):
    t.transform('apply_aggregates')
    t.end()


@test('django/apply-aggregates: no report after transform: apply_aggregates')
def _(t):
    t.no_report_after_transform('apply_aggregates')
    t.end()


@test('django/apply-aggregates: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-aggregates: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('django/apply-aggregates: transform: all aggregates move')
def _(t):
    source = "from django.contrib.postgres.aggregates import StringAgg\n\nStringAgg('a', ',')\n"
    output = "from django.db.models import StringAgg, Value\n\nStringAgg('a', Value(','))\n"
    t.transform_code(source, output)
    t.end()


@test('django/apply-aggregates: transform: Value is imported')
def _(t):
    source = (
        'from django.db.models import Value\n'
        'from django.contrib.postgres.aggregates import StringAgg\n'
        "StringAgg('a', ',')\n"
    )
    output = (
        'from django.db.models import Value\n'
        'from django.db.models import StringAgg\n'
        "StringAgg('a', Value(','))\n"
    )
    t.transform_code(source, output)
    t.end()


@test('django/apply-aggregates: transform: no delimiter')
def _(t):
    source = "from django.contrib.postgres.aggregates import StringAgg\nStringAgg('a')\n"
    output = "from django.db.models import StringAgg\nStringAgg('a')\n"
    t.transform_code(source, output)
    t.end()
