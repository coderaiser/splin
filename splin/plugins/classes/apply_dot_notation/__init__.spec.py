from splin.plugins.classes import apply_dot_notation as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/apply-dot-notation: report: apply_dot_notation')
def _(t):
    t.report(
        'apply_dot_notation',
        [
            'Use dot notation',
            'Use dot notation',
        ],
    )
    t.end()


@test('classes/apply-dot-notation: transform: apply_dot_notation')
def _(t):
    t.transform('apply_dot_notation')
    t.end()


@test('classes/apply-dot-notation: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/apply-dot-notation: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('classes: apply-dot-notation: report: nineteen_routes')
def _(t):
    t.report('nineteen_routes', ['Use dot notation', 'Use dot notation'])
    t.end()


@test('classes: apply-dot-notation: transform: nineteen_routes')
def _(t):
    t.transform('nineteen_routes')
    t.end()
