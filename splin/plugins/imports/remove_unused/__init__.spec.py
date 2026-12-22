from splin.plugins.imports import remove_unused as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('imports/remove-unused: report: remove_unused')
def _(t):
    t.report(
        'remove_unused',
        [
            "'os' is imported but never used",
            "'np' is imported but never used",
            "'path' is imported but never used",
            "'Any' is imported but never used",
            "'Optional' is imported but never used",
            "'re' is imported but never used",
        ],
    )
    t.end()


@test('imports/remove-unused: transform: remove_unused')
def _(t):
    t.transform('remove_unused')
    t.end()


@test('imports/remove-unused: transform: partial')
def _(t):
    t.transform('partial')
    t.end()


@test('imports/remove-unused: transform: module_in_from')
def _(t):
    t.transform('module_in_from')
    t.end()


@test('imports/remove-unused: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('imports/remove-unused: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()


@test('imports/remove-unused: no report: future')
def _(t):
    t.no_report('future')
    t.end()


@test('imports/remove-unused: no transform: future')
def _(t):
    t.no_transform('future')
    t.end()


@test('imports/remove-unused: no report: star')
def _(t):
    t.no_report('star')
    t.end()


@test('imports/remove-unused: no transform: star')
def _(t):
    t.no_transform('star')
    t.end()


@test('imports/remove-unused: no report: noqa')
def _(t):
    t.no_report('noqa')
    t.end()


@test('imports/remove-unused: no transform: noqa')
def _(t):
    t.no_transform('noqa')
    t.end()


@test('imports/remove-unused: no report: quoted')
def _(t):
    t.no_report('quoted')
    t.end()


@test('imports/remove-unused: no transform: quoted')
def _(t):
    t.no_transform('quoted')
    t.end()


@test('imports/remove-unused: no report: class_body')
def _(t):
    t.no_report('class_body')
    t.end()


@test('imports/remove-unused: no transform: class_body')
def _(t):
    t.no_transform('class_body')
    t.end()


@test('imports/remove-unused: no report: in_try')
def _(t):
    t.no_report('in_try')
    t.end()


@test('imports/remove-unused: no transform: in_try')
def _(t):
    t.no_transform('in_try')
    t.end()


@test('imports/remove-unused: no report: noqa_parens')
def _(t):
    t.no_report('noqa_parens')
    t.end()


@test('imports/remove-unused: no transform: noqa_parens')
def _(t):
    t.no_transform('noqa_parens')
    t.end()


@test('imports/remove-unused: no report: reexport')
def _(t):
    t.no_report('reexport')
    t.end()


@test('imports/remove-unused: no transform: reexport')
def _(t):
    t.no_transform('reexport')
    t.end()


@test('imports/remove-unused: no report: pyright_off')
def _(t):
    t.no_report('pyright_off')
    t.end()


@test('imports/remove-unused: no transform: pyright_off')
def _(t):
    t.no_transform('pyright_off')
    t.end()


@test('imports/remove-unused: no report: ruff_off')
def _(t):
    t.no_report('ruff_off')
    t.end()


@test('imports/remove-unused: no transform: ruff_off')
def _(t):
    t.no_transform('ruff_off')
    t.end()


@test('imports/remove-unused: no report: flake8_off')
def _(t):
    t.no_report('flake8_off')
    t.end()


@test('imports/remove-unused: no transform: flake8_off')
def _(t):
    t.no_transform('flake8_off')
    t.end()


@test('imports/remove-unused: report: other_code')
def _(t):
    t.report('other_code', ["'a' is imported but never used"])
    t.end()


@test('imports/remove-unused: transform: other_code')
def _(t):
    t.transform('other_code')
    t.end()


@test('imports/remove-unused: no report: conditional')
def _(t):
    t.no_report('conditional')
    t.end()


@test('imports/remove-unused: no report: with_guard')
def _(t):
    t.no_report('with_guard')
    t.end()
