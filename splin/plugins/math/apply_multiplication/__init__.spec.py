from splin.plugins.math import apply_multiplication as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('math/apply-multiplication: report: apply_multiplication')
def _(t):
    t.report(
        'apply_multiplication',
        [
            "Use '**' instead of a multiplication of a name by itself",
        ],
    )
    t.end()


@test('math/apply-multiplication: transform: apply_multiplication')
def _(t):
    t.transform('apply_multiplication')
    t.end()


@test('math/apply-multiplication: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('math/apply-multiplication: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
