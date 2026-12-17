from splin.plugins.tapify import switch_expected_with_result as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/switch-expected-with-result: report')
def _(t):
    t.report('switch', ['"result" should be before "expected"'] * 2)
    t.end()


@test('tapify/switch-expected-with-result: transform')
def _(t):
    t.transform('switch')
    t.end()


@test('tapify/switch-expected-with-result: no report')
def _(t):
    t.no_report('no_switch')
    t.end()


@test('tapify/switch-expected-with-result: no transform')
def _(t):
    t.no_transform('no_switch')
    t.end()
