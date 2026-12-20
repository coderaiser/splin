from splin.plugins.splin import remove_useless_match as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Avoid useless 'match'"


@test('splin/remove-useless-match: report: remove_useless_match')
def _(t):
    t.report('remove_useless_match', [MESSAGE, MESSAGE])
    t.end()


@test('splin/remove-useless-match: transform: remove_useless_match')
def _(t):
    t.transform('remove_useless_match')
    t.end()


@test('splin/remove-useless-match: report: remove_all')
def _(t):
    t.report('remove_all', [MESSAGE])
    t.end()


@test('splin/remove-useless-match: transform: remove_all')
def _(t):
    t.transform('remove_all')
    t.end()


@test('splin/remove-useless-match: report: empty')
def _(t):
    t.report('empty', [MESSAGE])
    t.end()


@test('splin/remove-useless-match: transform: empty')
def _(t):
    t.transform('empty')
    t.end()


@test('splin/remove-useless-match: report: starred')
def _(t):
    t.report('starred', [MESSAGE])
    t.end()


@test('splin/remove-useless-match: transform: starred')
def _(t):
    t.transform('starred')
    t.end()


@test('splin/remove-useless-match: no report: no_remove_useless_match')
def _(t):
    t.no_report('no_remove_useless_match')
    t.end()


@test('splin/remove-useless-match: no transform: no_remove_useless_match')
def _(t):
    t.no_transform('no_remove_useless_match')
    t.end()


@test('splin/remove-useless-match: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/remove-useless-match: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()


@test('splin/remove-useless-match: no report: no_return')
def _(t):
    t.no_report('no_return')
    t.end()


@test('splin/remove-useless-match: no transform: no_return')
def _(t):
    t.no_transform('no_return')
    t.end()


@test('splin/remove-useless-match: no report: no_match')
def _(t):
    t.no_report('no_match')
    t.end()


@test('splin/remove-useless-match: no transform: no_match')
def _(t):
    t.no_transform('no_match')
    t.end()
