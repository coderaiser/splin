from splin.plugins.regexp import apply_starts_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('regexp/apply-starts-with: report: apply_starts_with')
def _(t):
    t.report(
        'apply_starts_with',
        [
            "Use 'str.startswith()' instead of 're.match()'",
            "Use 'str.startswith()' instead of 're.match()'",
        ],
    )
    t.end()


@test('regexp/apply-starts-with: transform: apply_starts_with')
def _(t):
    t.transform('apply_starts_with')
    t.end()


@test('regexp/apply-starts-with: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('regexp/apply-starts-with: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
