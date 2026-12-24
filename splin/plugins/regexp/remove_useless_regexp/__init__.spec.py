from splin.plugins.regexp import remove_useless_regexp as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('regexp/remove-useless-regexp: report: remove_useless_regexp')
def _(t):
    t.report(
        'remove_useless_regexp',
        [
            'Use a string method instead of a regular expression',
            'Use a string method instead of a regular expression',
        ],
    )
    t.end()


@test('regexp/remove-useless-regexp: transform: remove_useless_regexp')
def _(t):
    t.transform('remove_useless_regexp')
    t.end()


@test('regexp/remove-useless-regexp: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('regexp/remove-useless-regexp: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
