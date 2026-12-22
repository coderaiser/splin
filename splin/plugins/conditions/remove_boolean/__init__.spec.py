from splin.plugins.conditions import remove_boolean as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/remove-boolean: report: boolean')
def _(t):
    t.report(
        'boolean',
        [
            'Remove useless comparison with a boolean',
            'Remove useless comparison with a boolean',
            'Remove useless comparison with a boolean',
            'Remove useless comparison with a boolean',
        ],
    )
    t.end()


@test('conditions/remove-boolean: transform: boolean')
def _(t):
    t.transform('boolean')
    t.end()


@test('conditions/remove-boolean: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/remove-boolean: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
