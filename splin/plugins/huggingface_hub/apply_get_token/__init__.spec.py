from splin.plugins.huggingface_hub import apply_get_token as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('huggingface_hub/apply-get-token: report: apply_get_token')
def _(t):
    t.report('apply_get_token', "Use 'get_token()' instead of 'HfFolder.get_token()'")
    t.end()


@test('huggingface_hub/apply-get-token: transform: apply_get_token')
def _(t):
    t.transform('apply_get_token')
    t.end()


@test('huggingface_hub/apply-get-token: no report after transform: apply_get_token')
def _(t):
    t.no_report_after_transform('apply_get_token')
    t.end()


@test('huggingface_hub/apply-get-token: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('huggingface_hub/apply-get-token: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('huggingface-hub/apply-get-token: transform: module')
def _(t):
    source = 'import huggingface_hub as hub\n\nhub.HfFolder.get_token()\n'
    output = 'import huggingface_hub as hub\n\nhub.get_token()\n'
    t.transform_code(source, output)
    t.end()
