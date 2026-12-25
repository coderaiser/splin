from splin.plugins.for_in import apply_entries as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/apply-entries: transform: apply_entries')
def _(t):
    t.transform('apply_entries')
    t.end()


@test('for-in/apply-entries: report: apply_entries')
def _(t):
    t.report('apply_entries', "Use 'items()' to get the key and the value")
    t.end()


@test('for-in/apply-entries: no report after transform: apply_entries')
def _(t):
    t.no_report_after_transform('apply_entries')
    t.end()


@test('for-in/apply-entries: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-entries: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('for-in: apply-entries: report: routes')
def _(t):
    t.report('routes', "Use 'items()' to get the key and the value")
    t.end()


@test('for-in: apply-entries: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
