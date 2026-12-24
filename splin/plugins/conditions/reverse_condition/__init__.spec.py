from splin.plugins.conditions import reverse_condition as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('conditions/reverse-condition: report: reverse_condition')
def _(t):
    t.report(
        'reverse_condition',
        [
            'Reverse the negated condition',
        ],
    )
    t.end()


@test('conditions/reverse-condition: transform: reverse_condition')
def _(t):
    t.transform('reverse_condition')
    t.end()


@test('conditions/reverse-condition: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('conditions/reverse-condition: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
