from splin.plugins.datetime import apply_utc as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('datetime/apply-utc: transform: apply_utc')
def _(t):
    t.transform('apply_utc')
    t.end()


@test('datetime/apply-utc: report: apply_utc')
def _(t):
    t.report('apply_utc', "Use 'datetime.UTC' instead of 'timezone.utc'")
    t.end()


@test('datetime/apply-utc: no report after transform: apply_utc')
def _(t):
    t.no_report_after_transform('apply_utc')
    t.end()


@test('datetime/apply-utc: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('datetime/apply-utc: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
