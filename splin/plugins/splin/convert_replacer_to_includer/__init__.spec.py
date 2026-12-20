from splin.plugins.splin import convert_replacer_to_includer as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/convert-replacer-to-includer: report: convert_replacer_to_includer')
def _(t):
    t.report('convert_replacer_to_includer', "Use 'includer' instead of 'replacer'")
    t.end()


@test('splin/convert-replacer-to-includer: transform: convert_replacer_to_includer')
def _(t):
    t.transform('convert_replacer_to_includer')
    t.end()


@test('splin/convert-replacer-to-includer: report: with_fix')
def _(t):
    t.report('with_fix', "Use 'includer' instead of 'replacer'")
    t.end()


@test('splin/convert-replacer-to-includer: transform: with_fix')
def _(t):
    t.transform('with_fix')
    t.end()


@test('splin/convert-replacer-to-includer: no report: different')
def _(t):
    t.no_report('different')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: different')
def _(t):
    t.no_transform('different')
    t.end()


@test('splin/convert-replacer-to-includer: no report: not_string')
def _(t):
    t.no_report('not_string')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: not_string')
def _(t):
    t.no_transform('not_string')
    t.end()


@test('splin/convert-replacer-to-includer: no report: not_string_value')
def _(t):
    t.no_report('not_string_value')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: not_string_value')
def _(t):
    t.no_transform('not_string_value')
    t.end()


@test('splin/convert-replacer-to-includer: no report: spread')
def _(t):
    t.no_report('spread')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: spread')
def _(t):
    t.no_transform('spread')
    t.end()


@test('splin/convert-replacer-to-includer: no report: empty')
def _(t):
    t.no_report('empty')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: empty')
def _(t):
    t.no_transform('empty')
    t.end()


@test('splin/convert-replacer-to-includer: no report: extra_statement')
def _(t):
    t.no_report('extra_statement')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: extra_statement')
def _(t):
    t.no_transform('extra_statement')
    t.end()


@test('splin/convert-replacer-to-includer: no report: no_dict')
def _(t):
    t.no_report('no_dict')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: no_dict')
def _(t):
    t.no_transform('no_dict')
    t.end()


@test('splin/convert-replacer-to-includer: no report: no_replace')
def _(t):
    t.no_report('no_replace')
    t.end()


@test('splin/convert-replacer-to-includer: no transform: no_replace')
def _(t):
    t.no_transform('no_replace')
    t.end()


@test('splin/convert-replacer-to-includer: transform: after_import')
def _(t):
    t.transform('after_import')
    t.end()
