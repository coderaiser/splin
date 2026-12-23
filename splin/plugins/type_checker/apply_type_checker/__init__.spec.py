from splin.plugins.type_checker import apply_type_checker as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('type-checker: apply-type-checker: report: type_of')
def _(t):
    t.report('type_of', "Convert type check of '_is_droppable' to type checker")
    t.end()


@test('type-checker: apply-type-checker: transform: type_of')
def _(t):
    t.transform('type_of')
    t.end()


@test('type-checker: apply-type-checker: transform: predicates')
def _(t):
    t.transform('predicates')
    t.end()


@test('type-checker: apply-type-checker: no transform: other')
def _(t):
    t.no_transform('other')
    t.end()


@test('type-checker: apply-type-checker: no report after transform')
def _(t):
    t.no_report_after_transform('type_of')
    t.end()


@test('type-checker: apply-type-checker: transform: one')
def _(t):
    t.transform('one')
    t.end()


@test('type-checker: apply-type-checker: transform: isinstance')
def _(t):
    t.transform('isinstance')
    t.end()


@test('type-checker: apply-type-checker: no transform: isinstance-other')
def _(t):
    t.no_transform('isinstance-other')
    t.end()
