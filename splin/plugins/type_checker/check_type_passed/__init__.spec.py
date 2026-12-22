from splin.plugins.type_checker import check_type_passed as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: check-type-passed: report: check_type_passed')
def _(t):
    t.report('check_type_passed', "Unknown type detected: 'Unknown'")
    t.end()


@test('type-checker: check-type-passed: report: not')
def _(t):
    t.report('not', "Unknown type detected: 'Unknown'")
    t.end()


@test('type-checker: check-type-passed: report: bare')
def _(t):
    t.report('bare', "Unknown type detected: 'Unknown'")
    t.end()


@test('type-checker: check-type-passed: no report: no_known')
def _(t):
    t.no_report('no_known')
    t.end()
