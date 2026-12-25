from splin.plugins.unittest import apply_assert_equal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('unittest/apply-assert-equal: transform: apply_assert_equal')
def _(t):
    t.transform('apply_assert_equal')
    t.end()


@test('unittest/apply-assert-equal: report: apply_assert_equal')
def _(t):
    t.report('apply_assert_equal', "Use 'assertEqual()' instead of 'assertEquals()'")
    t.end()


@test('unittest/apply-assert-equal: no report after transform: apply_assert_equal')
def _(t):
    t.no_report_after_transform('apply_assert_equal')
    t.end()


@test('unittest/apply-assert-equal: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('unittest/apply-assert-equal: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
