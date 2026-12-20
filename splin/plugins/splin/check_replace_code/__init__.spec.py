from splin.plugins.splin import check_replace_code as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/check-replace-code: report: replace')
def _(t):
    t.report('replace', ['Looks like template values not linked: ["__a"] -> ["__b"]'])
    t.end()


@test('splin/check-replace-code: report: invalid')
def _(t):
    t.report('invalid', ['Expected an expression (1:4)'])
    t.end()


@test('splin/check-replace-code: report: invalid_value')
def _(t):
    t.report('invalid_value', ['unexpected EOF while parsing (2:0)'])
    t.end()


@test('splin/check-replace-code: report: many')
def _(t):
    t.report(
        'many',
        [
            'Expected an expression (1:4)',
            'Looks like template values not linked: ["__a"] -> ["__a", "__c"]',
        ],
    )
    t.end()


@test('splin/check-replace-code: no report: valid')
def _(t):
    t.no_report('valid')
    t.end()


@test('splin/check-replace-code: no report: fn')
def _(t):
    t.no_report('fn')
    t.end()


@test('splin/check-replace-code: no report: match')
def _(t):
    t.no_report('match')
    t.end()


@test('splin/check-replace-code: no report: match_assign')
def _(t):
    t.no_report('match_assign')
    t.end()


@test('splin/check-replace-code: no report: empty')
def _(t):
    t.no_report('empty')
    t.end()


@test('splin/check-replace-code: no report: body')
def _(t):
    t.no_report('body')
    t.end()


@test('splin/check-replace-code: no report: identifier')
def _(t):
    t.no_report('identifier')
    t.end()


@test('splin/check-replace-code: no report: not_string')
def _(t):
    t.no_report('not_string')
    t.end()


@test('splin/check-replace-code: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/check-replace-code: no transform: replace')
def _(t):
    t.no_transform('replace')
    t.end()
