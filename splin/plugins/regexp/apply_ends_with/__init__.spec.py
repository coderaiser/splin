from splin.plugins.regexp import apply_ends_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('regexp/apply-ends-with: report: apply_ends_with')
def _(t):
    t.report(
        'apply_ends_with',
        [
            "Use 'str.endswith()' instead of 're.search()'",
        ],
    )
    t.end()


@test('regexp/apply-ends-with: transform: apply_ends_with')
def _(t):
    t.transform('apply_ends_with')
    t.end()


@test('regexp/apply-ends-with: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('regexp/apply-ends-with: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
