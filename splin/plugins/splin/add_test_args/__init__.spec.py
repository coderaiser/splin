from splin.plugins.splin import add_test_args as rule
from splin.test import create_test

test = create_test(__file__, rule)

MESSAGE = "Add 't' argument to the test"


@test('splin/add-test-args: report: add_test_args')
def _(t):
    t.report('add_test_args', [MESSAGE] * 3)
    t.end()


@test('splin/add-test-args: transform: add_test_args')
def _(t):
    t.transform('add_test_args')
    t.end()


@test('splin/add-test-args: no report: no_add_test_args')
def _(t):
    t.no_report('no_add_test_args')
    t.end()


@test('splin/add-test-args: no transform: no_add_test_args')
def _(t):
    t.no_transform('no_add_test_args')
    t.end()
