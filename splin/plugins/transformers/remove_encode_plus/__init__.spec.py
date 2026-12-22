from splin.plugins.transformers import remove_encode_plus as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/remove-encode-plus: report: remove_encode_plus')
def _(t):
    t.report('remove_encode_plus', "Call the tokenizer instead of 'encode_plus()'")
    t.end()


@test('transformers/remove-encode-plus: transform: remove_encode_plus')
def _(t):
    t.transform('remove_encode_plus')
    t.end()


@test('transformers/remove-encode-plus: no report after transform: remove_encode_plus')
def _(t):
    t.no_report_after_transform('remove_encode_plus')
    t.end()


@test('transformers/remove-encode-plus: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/remove-encode-plus: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
