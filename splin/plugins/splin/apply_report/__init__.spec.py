from splin.plugins.splin import apply_report as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-report: report: apply_report')
def _(t):
    t.report(
        'apply_report',
        [
            "Use 't.no_report(__a)' instead of 't.no_report(__a, __b)'",
            "Use 't.no_report_after_transform(__a)' "
            "instead of 't.no_report_after_transform(__a, __b)'",
            "Use 't.no_transform(__a)' instead of 't.no_transform(__a, __b)'",
        ],
    )
    t.end()


@test('splin/apply-report: transform: apply_report')
def _(t):
    t.transform('apply_report')
    t.end()


@test('splin/apply-report: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/apply-report: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('splin/apply-report: transform: operators')
def _(t):
    t.transform('operators')
    t.end()


@test('splin/apply-report: no report: kept')
def _(t):
    t.no_report('kept')
    t.end()
