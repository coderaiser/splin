from splin.plugins.django import apply_mail_keywords as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-mail-keywords: report: apply_mail_keywords')
def _(t):
    t.report('apply_mail_keywords', 'Pass the optional mail arguments by keyword')
    t.end()


@test('django/apply-mail-keywords: transform: apply_mail_keywords')
def _(t):
    t.transform('apply_mail_keywords')
    t.end()


@test('django/apply-mail-keywords: no report after transform: apply_mail_keywords')
def _(t):
    t.no_report_after_transform('apply_mail_keywords')
    t.end()


@test('django/apply-mail-keywords: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-mail-keywords: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
