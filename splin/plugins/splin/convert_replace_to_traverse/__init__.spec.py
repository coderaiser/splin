from splin.plugins.splin import convert_replace_to_traverse as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-replace-to-traverse: report: convert_replace_to_traverse')
def _(t):
    t.report(
        'convert_replace_to_traverse',
        "Use 'traverse' instead of 'replace' when using 'fix'",
    )
    t.end()


@test('splin/convert-replace-to-traverse: transform: convert_replace_to_traverse')
def _(t):
    t.transform('convert_replace_to_traverse')
    t.end()


@test('splin/convert-replace-to-traverse: transform: convert_replace_lambda')
def _(t):
    t.transform('convert_replace_lambda')
    t.end()


@test('splin/convert-replace-to-traverse: no report: no_convert_replace_to_traverse')
def _(t):
    t.no_report('no_convert_replace_to_traverse')
    t.end()


@test('splin/convert-replace-to-traverse: no transform: no_convert_replace_to_traverse')
def _(t):
    t.no_transform('no_convert_replace_to_traverse')
    t.end()
