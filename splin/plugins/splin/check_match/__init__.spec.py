from splin.plugins.splin import check_match as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/check-match: report: check_match')
def _(t):
    t.report('check_match', "Looks like 'match()' template absent in 'replace()'")
    t.end()


@test('splin/check-match: no transform: check_match')
def _(t):
    t.no_transform('check_match')
    t.end()


@test('splin/check-match: no report: no_check_match')
def _(t):
    t.no_report('no_check_match')
    t.end()


@test('splin/check-match: no transform: no_check_match')
def _(t):
    t.no_transform('no_check_match')
    t.end()


@test('splin/check-match: no report: dynamic')
def _(t):
    t.no_report('dynamic')
    t.end()


@test('splin/check-match: no transform: dynamic')
def _(t):
    t.no_transform('dynamic')
    t.end()


@test('splin/check-match: no report: dynamic_replace')
def _(t):
    t.no_report('dynamic_replace')
    t.end()


@test('splin/check-match: no transform: dynamic_replace')
def _(t):
    t.no_transform('dynamic_replace')
    t.end()


@test('splin/check-match: no report: starred')
def _(t):
    t.no_report('starred')
    t.end()


@test('splin/check-match: no transform: starred')
def _(t):
    t.no_transform('starred')
    t.end()


@test('splin/check-match: no report: name_key')
def _(t):
    t.no_report('name_key')
    t.end()


@test('splin/check-match: no transform: name_key')
def _(t):
    t.no_transform('name_key')
    t.end()


@test('splin/check-match: no report: no_return')
def _(t):
    t.no_report('no_return')
    t.end()


@test('splin/check-match: no transform: no_return')
def _(t):
    t.no_transform('no_return')
    t.end()


@test('splin/check-match: no report: no_match')
def _(t):
    t.no_report('no_match')
    t.end()


@test('splin/check-match: no transform: no_match')
def _(t):
    t.no_transform('no_match')
    t.end()


@test('splin/check-match: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/check-match: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()
