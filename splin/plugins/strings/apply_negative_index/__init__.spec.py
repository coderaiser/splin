from splin.plugins.strings import apply_negative_index as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/apply-negative-index: report: apply_negative_index')
def _(t):
    t.report(
        'apply_negative_index',
        [
            "Use a negative index instead of 'len()'",
            "Use a negative index instead of 'len()'",
        ],
    )
    t.end()


@test('strings/apply-negative-index: transform: apply_negative_index')
def _(t):
    t.transform('apply_negative_index')
    t.end()


@test('strings/apply-negative-index: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/apply-negative-index: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
