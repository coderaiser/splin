from splin.plugins.tapify import convert_no_error_to_not_ok as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test("tapify/convert-no-error-to-not-ok: report")
def _(t):
    t.report("convert_no_error_to_not_ok", [rule.report()] * 1)
    t.end()


@test("tapify/convert-no-error-to-not-ok: transform")
def _(t):
    t.transform("convert_no_error_to_not_ok")
    t.end()


@test("tapify/convert-no-error-to-not-ok: no report")
def _(t):
    t.no_report("no_convert_no_error_to_not_ok")
    t.end()


@test("tapify/convert-no-error-to-not-ok: no transform")
def _(t):
    t.no_transform("no_convert_no_error_to_not_ok")
    t.end()
