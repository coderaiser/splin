from splin.plugins.strings import remove_useless_escape as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('strings/remove-useless-escape: report: remove_useless_escape')
def _(t):
    t.report(
        'remove_useless_escape',
        [
            'Remove useless escape',
            'Remove useless escape',
            'Remove useless escape',
        ],
    )
    t.end()


@test('strings/remove-useless-escape: transform: remove_useless_escape')
def _(t):
    t.transform('remove_useless_escape')
    t.end()


@test('strings/remove-useless-escape: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('strings/remove-useless-escape: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
