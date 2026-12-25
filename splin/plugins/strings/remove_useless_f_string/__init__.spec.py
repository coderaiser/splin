from splin.plugins.strings import remove_useless_f_string as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/remove-useless-f-string: transform: remove_useless_f_string')
def _(t):
    t.transform('remove_useless_f_string')
    t.end()


@test('strings/remove-useless-f-string: report: remove_useless_f_string')
def _(t):
    t.report('remove_useless_f_string', "Remove 'f' of a string without values")
    t.end()


@test('strings/remove-useless-f-string: no report after transform: remove_useless_f_string')
def _(t):
    t.no_report_after_transform('remove_useless_f_string')
    t.end()


@test('strings/remove-useless-f-string: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/remove-useless-f-string: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
