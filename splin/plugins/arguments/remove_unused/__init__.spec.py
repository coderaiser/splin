from splin.plugins.arguments import remove_unused as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('arguments/remove-unused: report: remove_unused')
def _(t):
    t.report(
        'remove_unused',
        [
            "Avoid unused argument: 'first'",
            "Avoid unused argument: 'third'",
            "Avoid unused argument: 'one'",
        ],
    )
    t.end()


@test('arguments/remove-unused: transform: remove_unused')
def _(t):
    t.transform('remove_unused')
    t.end()


@test('arguments/remove-unused: transform: default_and_short_call')
def _(t):
    t.transform('default_and_short_call')
    t.end()


@test('arguments/remove-unused: transform: recursion')
def _(t):
    t.transform('recursion')
    t.end()


@test('arguments/remove-unused: no report: public')
def _(t):
    t.no_report('public')
    t.end()


@test('arguments/remove-unused: no transform: public')
def _(t):
    t.no_transform('public')
    t.end()


@test('arguments/remove-unused: no report: used')
def _(t):
    t.no_report('used')
    t.end()


@test('arguments/remove-unused: no transform: used')
def _(t):
    t.no_transform('used')
    t.end()


@test('arguments/remove-unused: no report: decorated')
def _(t):
    t.no_report('decorated')
    t.end()


@test('arguments/remove-unused: no transform: decorated')
def _(t):
    t.no_transform('decorated')
    t.end()


@test('arguments/remove-unused: no report: method')
def _(t):
    t.no_report('method')
    t.end()


@test('arguments/remove-unused: no transform: method')
def _(t):
    t.no_transform('method')
    t.end()


@test('arguments/remove-unused: no report: escaping')
def _(t):
    t.no_report('escaping')
    t.end()


@test('arguments/remove-unused: no transform: escaping')
def _(t):
    t.no_transform('escaping')
    t.end()


@test('arguments/remove-unused: no report: keyword_call')
def _(t):
    t.no_report('keyword_call')
    t.end()


@test('arguments/remove-unused: no transform: keyword_call')
def _(t):
    t.no_transform('keyword_call')
    t.end()


@test('arguments/remove-unused: no report: star_call')
def _(t):
    t.no_report('star_call')
    t.end()


@test('arguments/remove-unused: no transform: star_call')
def _(t):
    t.no_transform('star_call')
    t.end()


@test('arguments/remove-unused: no report: no_calls')
def _(t):
    t.no_report('no_calls')
    t.end()


@test('arguments/remove-unused: no transform: no_calls')
def _(t):
    t.no_transform('no_calls')
    t.end()


@test('arguments/remove-unused: no report: keyword_only')
def _(t):
    t.no_report('keyword_only')
    t.end()


@test('arguments/remove-unused: no transform: keyword_only')
def _(t):
    t.no_transform('keyword_only')
    t.end()


@test('arguments/remove-unused: no report: star_param')
def _(t):
    t.no_report('star_param')
    t.end()


@test('arguments/remove-unused: no transform: star_param')
def _(t):
    t.no_transform('star_param')
    t.end()


@test('arguments/remove-unused: no report: lambda_param')
def _(t):
    t.no_report('lambda_param')
    t.end()


@test('arguments/remove-unused: no transform: lambda_param')
def _(t):
    t.no_transform('lambda_param')
    t.end()


@test('arguments/remove-unused: no report: locals_call')
def _(t):
    t.no_report('locals_call')
    t.end()


@test('arguments/remove-unused: no transform: locals_call')
def _(t):
    t.no_transform('locals_call')
    t.end()


@test('arguments/remove-unused: no report: quoted')
def _(t):
    t.no_report('quoted')
    t.end()


@test('arguments/remove-unused: no transform: quoted')
def _(t):
    t.no_transform('quoted')
    t.end()


@test('arguments/remove-unused: no report: rebound')
def _(t):
    t.no_report('rebound')
    t.end()
