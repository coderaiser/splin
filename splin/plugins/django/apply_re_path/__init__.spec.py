from splin.plugins.django import apply_re_path as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-re-path: report: apply_re_path')
def _(t):
    t.report('apply_re_path', "Use 're_path()' instead of 'url()'")
    t.end()


@test('django/apply-re-path: transform: apply_re_path')
def _(t):
    t.transform('apply_re_path')
    t.end()


@test('django/apply-re-path: no report after transform: apply_re_path')
def _(t):
    t.no_report_after_transform('apply_re_path')
    t.end()


@test('django/apply-re-path: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-re-path: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('django/apply-re-path: transform: re_path is imported')
def _(t):
    source = 'from django.urls import re_path\nfrom django.conf.urls import include, url\n'
    output = 'from django.urls import re_path\nfrom django.conf.urls import include\n'
    t.transform_code(source, output)
    t.end()
