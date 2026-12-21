from splin.plugins.splin import convert_include_to_traverse as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use 'traverse' instead of 'include'"


@test('splin/convert-include-to-traverse: report: convert_include_to_traverse')
def _(t):
    t.report('convert_include_to_traverse', MESSAGE)
    t.end()


@test('splin/convert-include-to-traverse: transform: convert_include_to_traverse')
def _(t):
    t.transform('convert_include_to_traverse')
    t.end()


@test('splin/convert-include-to-traverse: no report: not_dict')
def _(t):
    t.no_report('not_dict')
    t.end()


@test('splin/convert-include-to-traverse: no transform: not_dict')
def _(t):
    t.no_transform('not_dict')
    t.end()


@test('splin/convert-include-to-traverse: no report: no_return')
def _(t):
    t.no_report('no_return')
    t.end()


@test('splin/convert-include-to-traverse: no transform: no_return')
def _(t):
    t.no_transform('no_return')
    t.end()


@test('splin/convert-include-to-traverse: no report: nested')
def _(t):
    t.no_report('nested')
    t.end()


@test('splin/convert-include-to-traverse: no transform: nested')
def _(t):
    t.no_transform('nested')
    t.end()


@test('splin/convert-include-to-traverse: no report: traverse')
def _(t):
    t.no_report('traverse')
    t.end()


@test('splin/convert-include-to-traverse: no transform: traverse')
def _(t):
    t.no_transform('traverse')
    t.end()
