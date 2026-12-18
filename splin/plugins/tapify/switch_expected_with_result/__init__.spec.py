from splin.plugins.tapify import switch_expected_with_result as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/switch-expected-with-result: report: switch')
def _(t):
    t.report('switch', '"result" should be before "expected"')
    t.end()


@test('tapify/switch-expected-with-result: transform: switch')
def _(t):
    t.transform('switch')
    t.end()


@test('tapify/switch-expected-with-result: no report: no_switch')
def _(t):
    t.no_report('no_switch')
    t.end()


@test('tapify/switch-expected-with-result: no transform: no_switch')
def _(t):
    t.no_transform('no_switch')
    t.end()
