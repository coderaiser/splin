from splin.plugins.returns import remove_useless as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('returns/remove-useless: report: return')
def _(t):
    t.report(
        'return',
        [
            "Remove useless 'return' at the end of the function",
            "Remove useless 'return' at the end of the function",
        ],
    )
    t.end()


@test('returns/remove-useless: transform: return')
def _(t):
    t.transform('return')
    t.end()


@test('returns/remove-useless: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/remove-useless: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
