from splin.plugins.splin import convert_replace_with_multiple as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-replace-with-multiple: transform: convert_replace_with_multiple')
def _(t):
    t.transform('convert_replace_with_multiple')
    t.end()


@test('splin/convert-replace-with-multiple: report: convert_replace_with_multiple')
def _(t):
    t.report('convert_replace_with_multiple', "Use 'replace_with_multiple()' to splice statements")
    t.end()


@test(
    'splin/convert-replace-with-multiple: no report after transform: convert_replace_with_multiple'
)
def _(t):
    t.no_report_after_transform('convert_replace_with_multiple')
    t.end()


@test('splin/convert-replace-with-multiple: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('splin/convert-replace-with-multiple: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('splin: convert-replace-with-multiple: no transform: nineteen_routes')
def _(t):
    t.no_transform('nineteen_routes')
    t.end()


@test('splin/convert-replace-with-multiple: transform: method')
def _(t):
    t.transform('method')
    t.end()


@test('splin/convert-replace-with-multiple: report: method')
def _(t):
    t.report(
        'method', "Use 'operator.replace_with_multiple()' instead of 'path.replace_with_multiple()'"
    )
    t.end()
