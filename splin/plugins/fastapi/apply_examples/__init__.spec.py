from splin.plugins.fastapi import apply_examples as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('fastapi/apply-examples: report: apply_examples')
def _(t):
    t.report('apply_examples', "Use 'examples' instead of 'example'")
    t.end()


@test('fastapi/apply-examples: transform: apply_examples')
def _(t):
    t.transform('apply_examples')
    t.end()


@test('fastapi/apply-examples: no report after transform: apply_examples')
def _(t):
    t.no_report_after_transform('apply_examples')
    t.end()


@test('fastapi/apply-examples: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('fastapi/apply-examples: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
