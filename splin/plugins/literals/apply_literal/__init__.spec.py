from splin.plugins.literals import apply_literal as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('literals/apply-literal: report: apply_literal')
def _(t):
    t.report(
        'apply_literal',
        [
            "Use '[]' instead of 'list()'",
            "Use '{}' instead of 'dict()'",
            "Use '()' instead of 'tuple()'",
        ],
    )
    t.end()


@test('literals/apply-literal: transform: apply_literal')
def _(t):
    t.transform('apply_literal')
    t.end()


@test('literals/apply-literal: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('literals/apply-literal: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
