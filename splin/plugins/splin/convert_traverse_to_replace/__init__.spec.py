from splin.plugins.splin import convert_traverse_to_replace as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use 'replace' instead of 'traverse' when it only replaces templates"


@test('splin/convert-traverse-to-replace: report: convert_traverse_to_replace')
def _(t):
    t.report('convert_traverse_to_replace', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-replace: transform: convert_traverse_to_replace')
def _(t):
    t.transform('convert_traverse_to_replace')
    t.end()


@test('splin/convert-traverse-to-replace: report: with_options')
def _(t):
    t.report('with_options', MESSAGE)
    t.end()


@test('splin/convert-traverse-to-replace: transform: with_options')
def _(t):
    t.transform('with_options')
    t.end()


@test('splin/convert-traverse-to-replace: no report: no_convert_traverse_to_replace')
def _(t):
    t.no_report('no_convert_traverse_to_replace')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: no_convert_traverse_to_replace')
def _(t):
    t.no_transform('no_convert_traverse_to_replace')
    t.end()


@test('splin/convert-traverse-to-replace: no report: with_fix')
def _(t):
    t.no_report('with_fix')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: with_fix')
def _(t):
    t.no_transform('with_fix')
    t.end()


@test('splin/convert-traverse-to-replace: no report: with_fix_assign')
def _(t):
    t.no_report('with_fix_assign')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: with_fix_assign')
def _(t):
    t.no_transform('with_fix_assign')
    t.end()


@test('splin/convert-traverse-to-replace: no report: with_push')
def _(t):
    t.no_report('with_push')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: with_push')
def _(t):
    t.no_transform('with_push')
    t.end()


@test('splin/convert-traverse-to-replace: no report: push')
def _(t):
    t.no_report('push')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: push')
def _(t):
    t.no_transform('push')
    t.end()


@test('splin/convert-traverse-to-replace: no report: function')
def _(t):
    t.no_report('function')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: function')
def _(t):
    t.no_transform('function')
    t.end()


@test('splin/convert-traverse-to-replace: no report: identifier')
def _(t):
    t.no_report('identifier')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: identifier')
def _(t):
    t.no_transform('identifier')
    t.end()


@test('splin/convert-traverse-to-replace: no report: starred')
def _(t):
    t.no_report('starred')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: starred')
def _(t):
    t.no_transform('starred')
    t.end()


@test('splin/convert-traverse-to-replace: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()


@test('splin/convert-traverse-to-replace: no report: no_return')
def _(t):
    t.no_report('no_return')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: no_return')
def _(t):
    t.no_transform('no_return')
    t.end()


@test('splin/convert-traverse-to-replace: no report: not_string_key')
def _(t):
    t.no_report('not_string_key')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: not_string_key')
def _(t):
    t.no_transform('not_string_key')
    t.end()


@test('splin/convert-traverse-to-replace: no report: nested')
def _(t):
    t.no_report('nested')
    t.end()


@test('splin/convert-traverse-to-replace: no transform: nested')
def _(t):
    t.no_transform('nested')
    t.end()
