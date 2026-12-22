from splin.plugins.arguments import apply_none_default as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('arguments/apply-none-default: report: apply_none_default')
def _(t):
    t.report(
        'apply_none_default',
        [
            "Use 'None' as the default of 'a, b'",
            "Use 'None' as the default of 'c'",
            "Use 'None' as the default of 'a'",
        ],
    )
    t.end()


@test('arguments/apply-none-default: transform: apply_none_default')
def _(t):
    t.transform('apply_none_default')
    t.end()


@test('arguments/apply-none-default: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('arguments/apply-none-default: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
