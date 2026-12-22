from splin.plugins.transformers import apply_training_arguments as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/apply-training-arguments: report: apply_training_arguments')
def _(t):
    t.report('apply_training_arguments', "Use the new names of 'TrainingArguments'")
    t.end()


@test('transformers/apply-training-arguments: transform: apply_training_arguments')
def _(t):
    t.transform('apply_training_arguments')
    t.end()


@test('transformers/apply-training-arguments: no report after transform: apply_training_arguments')
def _(t):
    t.no_report_after_transform('apply_training_arguments')
    t.end()


@test('transformers/apply-training-arguments: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/apply-training-arguments: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
