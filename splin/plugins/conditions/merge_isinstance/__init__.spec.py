from splin.plugins.conditions import merge_isinstance as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/merge-isinstance: report: merge_isinstance')
def _(t):
    t.report('merge_isinstance', ["Merge 'isinstance()' calls", "Merge 'isinstance()' calls"])
    t.end()


@test('conditions/merge-isinstance: transform: merge_isinstance')
def _(t):
    t.transform('merge_isinstance')
    t.end()


@test('conditions/merge-isinstance: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/merge-isinstance: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: merge-isinstance: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()


@test('conditions: merge-isinstance: report: checker_routes')
def _(t):
    t.report('checker_routes', ["Merge 'isinstance()' calls"])
    t.end()


@test('conditions: merge-isinstance: transform: checker_routes')
def _(t):
    t.transform('checker_routes')
    t.end()
