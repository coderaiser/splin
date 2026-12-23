from splin.plugins.arguments import remove_useless as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('arguments/remove-useless: report: extra')
def _(t):
    t.report(
        'extra',
        [
            "Remove useless arguments of 'f'",
            "Remove useless arguments of 'f'",
            "Remove useless arguments of 'z'",
        ],
    )
    t.end()


@test('arguments/remove-useless: transform: extra')
def _(t):
    t.transform('extra')
    t.end()


@test('arguments/remove-useless: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('arguments/remove-useless: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('arguments: remove-useless: report: routes')
def _(t):
    t.report('routes', ["Remove useless arguments of 'f'"])
    t.end()


@test('arguments: remove-useless: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
