from splin.plugins.django import apply_gettext as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('django/apply-gettext: report: apply_gettext')
def _(t):
    t.report('apply_gettext', "Use the new names of 'gettext' and 'force_str'")
    t.end()


@test('django/apply-gettext: transform: apply_gettext')
def _(t):
    t.transform('apply_gettext')
    t.end()


@test('django/apply-gettext: no report after transform: apply_gettext')
def _(t):
    t.no_report_after_transform('apply_gettext')
    t.end()


@test('django/apply-gettext: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('django/apply-gettext: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('django/apply-gettext: transform: attribute name is kept')
def _(t):
    source = 'from django.utils.encoding import force_text\n\nobj.force_text(force_text(a))\n'
    output = 'from django.utils.encoding import force_str\n\nobj.force_text(force_str(a))\n'
    t.transform_code(source, output)
    t.end()


@test('django/apply-gettext: transform: module of a call')
def _(t):
    source = 'from django.utils import translation\n\nfactory().ugettext(translation.ugettext(a))\n'
    output = 'from django.utils import translation\n\nfactory().ugettext(translation.gettext(a))\n'
    t.transform_code(source, output)
    t.end()


@test('django/apply-gettext: transform: keyword is kept')
def _(t):
    source = 'from django.utils.encoding import force_text\nf(force_text=force_text(a))\n'
    output = 'from django.utils.encoding import force_str\nf(force_text=force_str(a))\n'
    t.transform_code(source, output)
    t.end()
