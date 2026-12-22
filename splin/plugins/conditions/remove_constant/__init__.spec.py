from splin.plugins.conditions import remove_constant as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-constant: report: constant')
def _(t):
    t.report(
        'constant',
        [
            'Remove constant condition',
            'Remove constant condition',
            'Remove constant condition',
            'Remove constant condition',
            'Remove constant condition',
        ],
    )
    t.end()


@test('conditions/remove-constant: transform: constant')
def _(t):
    t.transform('constant')
    t.end()


@test('conditions/remove-constant: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-constant: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
