from splin.plugins.types import apply_type_alias as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/apply-type-alias: report: apply_type_alias')
def _(t):
    t.report('apply_type_alias', ["Use 'type' statement instead of 'TypeAlias'"])
    t.end()


@test('types/apply-type-alias: transform: apply_type_alias')
def _(t):
    t.transform('apply_type_alias')
    t.end()


@test('types/apply-type-alias: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/apply-type-alias: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
