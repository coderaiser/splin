from splin.plugins import merge_duplicate_functions as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Merge duplicate function '{}'"


@test('merge-duplicate-functions: report: duplicate')
def _(t):
    t.report(
        'duplicate',
        [
            MESSAGE.format('plus'),
            MESSAGE.format('total'),
        ],
    )
    t.end()


@test('merge-duplicate-functions: transform: duplicate')
def _(t):
    t.transform('duplicate')
    t.end()


@test('merge-duplicate-functions: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('merge-duplicate-functions: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('merge-duplicate-functions: report: nineteen_routes')
def _(t):
    t.report('nineteen_routes', ["Merge duplicate function 'd'"])
    t.end()


@test('merge-duplicate-functions: transform: nineteen_routes')
def _(t):
    t.transform('nineteen_routes')
    t.end()
