from splin.plugins.type_checker import check_if_success_possible as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: check-if-success-possible: report: check_if_success_possible')
def _(t):
    t.report(
        'check_if_success_possible',
        "Success path ('+') is absent in Type Checker, all branches route to fail ('-')",
    )
    t.end()


@test('type-checker: check-if-success-possible: no report: no_success')
def _(t):
    t.no_report('no_success')
    t.end()


@test('type-checker: check-if-success-possible: no report: no_empty')
def _(t):
    t.no_report('no_empty')
    t.end()


@test('type-checker: check-if-success-possible: no report: no_not_a_list')
def _(t):
    t.no_report('no_not_a_list')
    t.end()


@test('type-checker: check-if-success-possible: no report: no_another_call')
def _(t):
    t.no_report('no_another_call')
    t.end()


@test('type-checker: check-if-success-possible: no report: no_method')
def _(t):
    t.no_report('no_method')
    t.end()


@test('type-checker: check-if-success-possible: no report: no_arguments')
def _(t):
    t.no_report('no_arguments')
    t.end()
