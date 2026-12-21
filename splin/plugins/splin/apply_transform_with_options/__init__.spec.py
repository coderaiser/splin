from splin.plugins.splin import apply_transform_with_options as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use 't.transform_with_options()' instead of 't.transform()'"


@test('splin/apply-transform-with-options: report: apply_transform_with_options')
def _(t):
    t.report('apply_transform_with_options', MESSAGE)
    t.end()


@test('splin/apply-transform-with-options: transform: apply_transform_with_options')
def _(t):
    t.transform('apply_transform_with_options')
    t.end()


@test('splin/apply-transform-with-options: report: number')
def _(t):
    t.report('number', MESSAGE)
    t.end()


@test('splin/apply-transform-with-options: transform: number')
def _(t):
    t.transform('number')
    t.end()


@test('splin/apply-transform-with-options: report: float')
def _(t):
    t.report('float', MESSAGE)
    t.end()


@test('splin/apply-transform-with-options: transform: float')
def _(t):
    t.transform('float')
    t.end()


@test('splin/apply-transform-with-options: report: without_options')
def _(t):
    t.report('without_options', MESSAGE)
    t.end()


@test('splin/apply-transform-with-options: transform: without_options')
def _(t):
    t.transform('without_options')
    t.end()


@test('splin/apply-transform-with-options: no report: empty')
def _(t):
    t.no_report('empty')
    t.end()


@test('splin/apply-transform-with-options: no transform: empty')
def _(t):
    t.no_transform('empty')
    t.end()


@test('splin/apply-transform-with-options: no report: empty_with_options')
def _(t):
    t.no_report('empty_with_options')
    t.end()


@test('splin/apply-transform-with-options: no transform: empty_with_options')
def _(t):
    t.no_transform('empty_with_options')
    t.end()


@test('splin/apply-transform-with-options: no report: not_literal')
def _(t):
    t.no_report('not_literal')
    t.end()


@test('splin/apply-transform-with-options: no transform: not_literal')
def _(t):
    t.no_transform('not_literal')
    t.end()


@test('splin/apply-transform-with-options: no report: starred')
def _(t):
    t.no_report('starred')
    t.end()


@test('splin/apply-transform-with-options: no transform: starred')
def _(t):
    t.no_transform('starred')
    t.end()


@test('splin/apply-transform-with-options: no report: not_dict')
def _(t):
    t.no_report('not_dict')
    t.end()


@test('splin/apply-transform-with-options: no transform: not_dict')
def _(t):
    t.no_transform('not_dict')
    t.end()


@test('splin/apply-transform-with-options: no report: no_options')
def _(t):
    t.no_report('no_options')
    t.end()


@test('splin/apply-transform-with-options: no transform: no_options')
def _(t):
    t.no_transform('no_options')
    t.end()
