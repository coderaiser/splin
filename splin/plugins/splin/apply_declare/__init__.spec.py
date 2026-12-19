from splin.plugins.splin import apply_declare as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-declare: report: apply_declare')
def _(t):
    t.report('apply_declare', "Use 'Declarator' instead of 'operator.declare()'")
    t.end()


@test('splin/apply-declare: transform: apply_declare')
def _(t):
    t.transform('apply_declare')
    t.end()


@test('splin/apply-declare: transform: inline')
def _(t):
    t.transform('inline')
    t.end()


@test('splin/apply-declare: transform: other_name')
def _(t):
    t.transform('other_name')
    t.end()


@test('splin/apply-declare: no report: no_import')
def _(t):
    t.no_report('no_import')
    t.end()


@test('splin/apply-declare: no report: no_report_attribute')
def _(t):
    t.no_report('no_report_attribute')
    t.end()


@test('splin/apply-declare: no report: other_rule')
def _(t):
    t.no_report('other_rule')
    t.end()


@test('splin/apply-declare: no report: no_declare')
def _(t):
    t.no_report('no_declare')
    t.end()


@test('splin/apply-declare: no transform: other_rule')
def _(t):
    t.no_transform('other_rule')
    t.end()
