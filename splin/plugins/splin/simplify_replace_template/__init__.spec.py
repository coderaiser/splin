from splin.plugins.splin import simplify_replace_template as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = 'Simplify replace template'


@test('splin/simplify-replace-template: report: simplify_replace_template')
def _(t):
    t.report('simplify_replace_template', [MESSAGE, MESSAGE])
    t.end()


@test('splin/simplify-replace-template: transform: simplify_replace_template')
def _(t):
    t.transform('simplify_replace_template')
    t.end()


@test('splin/simplify-replace-template: report: starred')
def _(t):
    t.report('starred', [MESSAGE])
    t.end()


@test('splin/simplify-replace-template: transform: starred')
def _(t):
    t.transform('starred')
    t.end()


@test('splin/simplify-replace-template: no report: no_simplify_replace_template')
def _(t):
    t.no_report('no_simplify_replace_template')
    t.end()


@test('splin/simplify-replace-template: no transform: no_simplify_replace_template')
def _(t):
    t.no_transform('no_simplify_replace_template')
    t.end()


@test('splin/simplify-replace-template: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/simplify-replace-template: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()


@test('splin/simplify-replace-template: no report: no_return')
def _(t):
    t.no_report('no_return')
    t.end()


@test('splin/simplify-replace-template: no transform: no_return')
def _(t):
    t.no_transform('no_return')
    t.end()


@test('splin/simplify-replace-template: no report: no_replace')
def _(t):
    t.no_report('no_replace')
    t.end()


@test('splin/simplify-replace-template: no transform: no_replace')
def _(t):
    t.no_transform('no_replace')
    t.end()
