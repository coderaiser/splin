from splin.plugins.types import apply_union_operator as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/apply-union-operator: report: apply_union_operator')
def _(t):
    t.report(
        'apply_union_operator',
        [
            "Use '|' instead of 'Optional' and 'Union'",
            "Use '|' instead of 'Optional' and 'Union'",
            "Use '|' instead of 'Optional' and 'Union'",
        ],
    )
    t.end()


@test('types/apply-union-operator: transform: apply_union_operator')
def _(t):
    t.transform('apply_union_operator')
    t.end()


@test('types/apply-union-operator: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/apply-union-operator: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
