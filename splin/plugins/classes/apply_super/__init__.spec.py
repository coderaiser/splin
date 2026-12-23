from splin.plugins.classes import apply_super as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/apply-super: report: apply_super')
def _(t):
    t.report('apply_super', ["Use 'super()' without arguments", "Use 'super()' without arguments"])
    t.end()


@test('classes/apply-super: transform: apply_super')
def _(t):
    t.transform('apply_super')
    t.end()


@test('classes/apply-super: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/apply-super: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('classes: apply-super: report: nineteen_routes')
def _(t):
    t.report('nineteen_routes', ["Use 'super()' without arguments"])
    t.end()


@test('classes: apply-super: transform: nineteen_routes')
def _(t):
    t.transform('nineteen_routes')
    t.end()
