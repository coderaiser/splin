from splin.plugins.huggingface_hub import apply_token as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('huggingface_hub/apply-token: report: apply_token')
def _(t):
    t.report('apply_token', "Use 'token' instead of 'use_auth_token'")
    t.end()


@test('huggingface_hub/apply-token: transform: apply_token')
def _(t):
    t.transform('apply_token')
    t.end()


@test('huggingface_hub/apply-token: no report after transform: apply_token')
def _(t):
    t.no_report_after_transform('apply_token')
    t.end()


@test('huggingface_hub/apply-token: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('huggingface_hub/apply-token: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
