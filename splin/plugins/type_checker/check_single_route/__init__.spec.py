from splin.plugins.type_checker import check_single_route as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = 'A type checker with one route is useless, use a function'


@test('type-checker: check-single-route: report: check_single_route')
def _(t):
    t.report('check_single_route', [MESSAGE] * 2)
    t.end()


@test('type-checker: check-single-route: no report: no_many')
def _(t):
    t.no_report('no_many')
    t.end()
