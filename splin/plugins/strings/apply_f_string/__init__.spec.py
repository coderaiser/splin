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


@test('strings/apply-f-string: report: numbered')
def _(t):
    t.report(
        'numbered',
        [
            "Use an f-string instead of 'format()'",
            "Use an f-string instead of 'format()'",
        ],
    )
    t.end()


@test('strings/apply-f-string: transform: numbered')
def _(t):
    t.transform('numbered')
    t.end()


@test('strings/apply-f-string: report: percent')
def _(t):
    t.report(
        'percent',
        [
            "Use an f-string instead of '%'",
            "Use an f-string instead of '%'",
        ],
    )
    t.end()


@test('strings/apply-f-string: transform: percent')
def _(t):
    t.transform('percent')
    t.end()


@test('strings/apply-f-string: report: concat')
def _(t):
    t.report(
        'concat',
        [
            "Use an f-string instead of '+'",
            "Use an f-string instead of '+'",
        ],
    )
    t.end()


@test('strings/apply-f-string: transform: concat')
def _(t):
    t.transform('concat')
    t.end()
