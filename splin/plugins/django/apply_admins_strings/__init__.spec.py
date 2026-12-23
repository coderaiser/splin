from splin.plugins.django import apply_admins_strings as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-admins-strings: report: apply_admins_strings')
def _(t):
    t.report(
        'apply_admins_strings', "Use email strings instead of tuples in 'ADMINS' and 'MANAGERS'"
    )
    t.end()


@test('django/apply-admins-strings: transform: apply_admins_strings')
def _(t):
    t.transform('apply_admins_strings')
    t.end()


@test('django/apply-admins-strings: no report after transform: apply_admins_strings')
def _(t):
    t.no_report_after_transform('apply_admins_strings')
    t.end()


@test('django/apply-admins-strings: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-admins-strings: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('django: apply-admins-strings: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
