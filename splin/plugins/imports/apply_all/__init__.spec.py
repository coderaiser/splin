from splin.plugins.imports import apply_all as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Add public names to '__all__'"


@test('imports/apply-all: report: reexport')
def _(t):
    t.report('reexport', [MESSAGE] * 1)
    t.end()


@test('imports/apply-all: transform: reexport')
def _(t):
    t.transform('reexport')
    t.end()


@test('imports/apply-all: report: partial')
def _(t):
    t.report('partial', [MESSAGE] * 1)
    t.end()


@test('imports/apply-all: transform: partial')
def _(t):
    t.transform('partial')
    t.end()


@test('imports/apply-all: report: guarded')
def _(t):
    t.report('guarded', [MESSAGE] * 1)
    t.end()


@test('imports/apply-all: transform: guarded')
def _(t):
    t.transform('guarded')
    t.end()


@test('imports/apply-all: no report: complete')
def _(t):
    t.no_report('complete')
    t.end()


@test('imports/apply-all: no transform: complete')
def _(t):
    t.no_transform('complete')
    t.end()


@test('imports/apply-all: no report: star')
def _(t):
    t.no_report('star')
    t.end()


@test('imports/apply-all: no transform: star')
def _(t):
    t.no_transform('star')
    t.end()


@test('imports/apply-all: no report: no_reexport')
def _(t):
    t.no_report('no_reexport')
    t.end()


@test('imports/apply-all: no transform: no_reexport')
def _(t):
    t.no_transform('no_reexport')
    t.end()


@test('imports/apply-all: no report: dynamic')
def _(t):
    t.no_report('dynamic')
    t.end()


@test('imports/apply-all: no transform: dynamic')
def _(t):
    t.no_transform('dynamic')
    t.end()


@test('imports/apply-all: no report: computed')
def _(t):
    t.no_report('computed')
    t.end()


@test('imports/apply-all: no transform: computed')
def _(t):
    t.no_transform('computed')
    t.end()


@test('imports/apply-all: transform: tuple')
def _(t):
    t.transform('tuple')
    t.end()


@test('imports/apply-all: report: tuple')
def _(t):
    t.report('tuple', [MESSAGE])
    t.end()


@test('imports: apply-all: report: routes')
def _(t):
    t.report('routes', ["Add public names to '__all__'"])
    t.end()


@test('imports: apply-all: transform: routes')
def _(t):
    t.transform('routes')
    t.end()


@test('imports: apply-all: report: checker_routes')
def _(t):
    t.report('checker_routes', ["Add public names to '__all__'"])
    t.end()


@test('imports: apply-all: transform: checker_routes')
def _(t):
    t.transform('checker_routes')
    t.end()
