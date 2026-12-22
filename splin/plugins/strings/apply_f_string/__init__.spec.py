from splin.plugins.strings import apply_f_string as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/apply-f-string: report: apply_f_string')
def _(t):
    t.report(
        'apply_f_string',
        ["Use an f-string instead of 'format()'", "Use an f-string instead of 'format()'"],
    )
    t.end()


@test('strings/apply-f-string: transform: apply_f_string')
def _(t):
    t.transform('apply_f_string')
    t.end()


@test('strings/apply-f-string: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/apply-f-string: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
