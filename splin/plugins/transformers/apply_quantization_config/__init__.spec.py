from splin.plugins.transformers import apply_quantization_config as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/apply-quantization-config: report: apply_quantization_config')
def _(t):
    t.report(
        'apply_quantization_config',
        "Use 'quantization_config' instead of 'load_in_4bit' and 'load_in_8bit'",
    )
    t.end()


@test('transformers/apply-quantization-config: transform: apply_quantization_config')
def _(t):
    t.transform('apply_quantization_config')
    t.end()


@test(
    'transformers/apply-quantization-config: no report after transform: apply_quantization_config'
)
def _(t):
    t.no_report_after_transform('apply_quantization_config')
    t.end()


@test('transformers/apply-quantization-config: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/apply-quantization-config: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('transformers/apply-quantization-config: transform: module')
def _(t):
    t.transform('module')
    t.end()


@test('transformers/apply-quantization-config: transform: local_import')
def _(t):
    t.transform('local_import')
    t.end()
