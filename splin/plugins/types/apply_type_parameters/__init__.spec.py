from splin.plugins.types import apply_type_parameters as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/apply-type-parameters: report: apply_type_parameters')
def _(t):
    t.report(
        'apply_type_parameters',
        [
            "Use type parameter 'T' instead of 'TypeVar'",
            "Use type parameter 'K' instead of 'TypeVar'",
        ],
    )
    t.end()


@test('types/apply-type-parameters: transform: apply_type_parameters')
def _(t):
    t.transform('apply_type_parameters')
    t.end()


@test('types/apply-type-parameters: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/apply-type-parameters: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('types: apply-type-parameters: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()


@test('types: apply-type-parameters: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
