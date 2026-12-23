from splin.plugins.conditions import merge_if_statements as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Merge nested 'if' statements"


@test('conditions/merge-if-statements: report: nested')
def _(t):
    t.report('nested', [MESSAGE] * 2)
    t.end()


@test('conditions/merge-if-statements: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('conditions/merge-if-statements: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/merge-if-statements: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('conditions: merge-if-statements: report: routes')
def _(t):
    t.report(
        'routes',
        [
            "Merge nested 'if' statements",
            "Merge nested 'if' statements",
            "Merge nested 'if' statements",
        ],
    )
    t.end()


@test('conditions: merge-if-statements: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
