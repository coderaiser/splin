from splin.plugins.transformers import apply_processing_class as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/apply-processing-class: report: apply_processing_class')
def _(t):
    t.report('apply_processing_class', "Use 'processing_class' instead of 'tokenizer'")
    t.end()


@test('transformers/apply-processing-class: transform: apply_processing_class')
def _(t):
    t.transform('apply_processing_class')
    t.end()


@test('transformers/apply-processing-class: no report after transform: apply_processing_class')
def _(t):
    t.no_report_after_transform('apply_processing_class')
    t.end()


@test('transformers/apply-processing-class: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/apply-processing-class: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
