from splin.plugins.strings import apply_starts_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/apply-starts-with: report: apply_starts_with')
def _(t):
    t.report(
        'apply_starts_with',
        [
            "Use 'startswith()' instead of the slice",
            "Use 'endswith()' instead of the slice",
            "Use 'startswith()' instead of the slice",
            "Use 'startswith()' instead of the slice",
        ],
    )
    t.end()


@test('strings/apply-starts-with: transform: apply_starts_with')
def _(t):
    t.transform('apply_starts_with')
    t.end()


@test('strings/apply-starts-with: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/apply-starts-with: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
