from splin.plugins.transformers import apply_image_text_to_text as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/apply-image-text-to-text: report: apply_image_text_to_text')
def _(t):
    t.report(
        'apply_image_text_to_text',
        "Use 'AutoModelForImageTextToText' instead of 'AutoModelForVision2Seq'",
    )
    t.end()


@test('transformers/apply-image-text-to-text: transform: apply_image_text_to_text')
def _(t):
    t.transform('apply_image_text_to_text')
    t.end()


@test('transformers/apply-image-text-to-text: no report after transform: apply_image_text_to_text')
def _(t):
    t.no_report_after_transform('apply_image_text_to_text')
    t.end()


@test('transformers/apply-image-text-to-text: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/apply-image-text-to-text: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
