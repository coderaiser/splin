from splin.plugins.pandas import apply_read_csv as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('pandas/apply-read-csv: report: apply_read_csv')
def _(t):
    t.report('apply_read_csv', ["Use 'read_csv()' instead of 'read_table()'"] * 3)
    t.end()


@test('pandas/apply-read-csv: transform: apply_read_csv')
def _(t):
    t.transform('apply_read_csv')
    t.end()


@test('pandas/apply-read-csv: no report after transform: apply_read_csv')
def _(t):
    t.no_report_after_transform('apply_read_csv')
    t.end()


@test('pandas/apply-read-csv: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('pandas/apply-read-csv: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
