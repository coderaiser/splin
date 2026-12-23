from splin.plugins.splin import apply_type_check as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-type-check: report: apply_type_check')
def _(t):
    t.report(
        'apply_type_check',
        [
            "Use 'isImportStar()' to check the type",
            "Use 'isDictComp()' to check the type",
            "Use 'isName()' to check the type",
        ],
    )
    t.end()


@test('splin/apply-type-check: transform: apply_type_check')
def _(t):
    t.transform('apply_type_check')
    t.end()


@test('splin/apply-type-check: report: babel')
def _(t):
    t.report(
        'babel',
        [
            "Use 'isName()' to check the type",
            "Use 'isExpr()' to check the type",
        ],
    )
    t.end()


@test('splin/apply-type-check: transform: babel')
def _(t):
    t.transform('babel')
    t.end()


@test('splin/apply-type-check: no report: no_apply_type_check')
def _(t):
    t.no_report('no_apply_type_check')
    t.end()


@test('splin/apply-type-check: no transform: no_apply_type_check')
def _(t):
    t.no_transform('no_apply_type_check')
    t.end()


@test('splin/apply-type-check: no report after transform: apply_type_check')
def _(t):
    t.no_report_after_transform('apply_type_check')
    t.end()
