from splin.plugins.splin import apply_name_to_is_identifier as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-name-to-is-identifier: report: name')
def _(t):
    t.report('name', "Use `value='push'` instead of 'push'")
    t.end()


@test('splin/apply-name-to-is-identifier: transform: name')
def _(t):
    t.transform('name')
    t.end()


@test('splin/apply-name-to-is-identifier: no report: keyword')
def _(t):
    t.no_report('keyword')
    t.end()
