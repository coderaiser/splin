from splin.plugins import remove_unreachable_code as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = 'Remove unreachable code'


@test('remove-unreachable-code: report: unreachable')
def _(t):
    t.report('unreachable', [MESSAGE] * 4)
    t.end()


@test('remove-unreachable-code: transform: unreachable')
def _(t):
    t.transform('unreachable')
    t.end()


@test('remove-unreachable-code: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('remove-unreachable-code: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
