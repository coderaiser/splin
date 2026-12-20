from splin.plugins.splin import convert_replace_with as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Use 'replace_with(path, node)' instead of 'path.replace_with(node)'"


@test('splin/convert-replace-with: report: convert_replace_with')
def _(t):
    t.report('convert_replace_with', [MESSAGE] * 4)
    t.end()


@test('splin/convert-replace-with: transform: convert_replace_with')
def _(t):
    t.transform('convert_replace_with')
    t.end()


@test('splin/convert-replace-with: no report: no_convert_replace_with')
def _(t):
    t.no_report('no_convert_replace_with')
    t.end()


@test('splin/convert-replace-with: no transform: no_convert_replace_with')
def _(t):
    t.no_transform('no_convert_replace_with')
    t.end()
