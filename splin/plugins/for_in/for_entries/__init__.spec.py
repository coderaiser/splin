from splin.plugins.for_in import for_entries as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/for-entries: report: entries')
def _(t):
    t.report(
        'entries',
        [
            "Use 'enumerate()' instead of 'range(len())'",
            "Use 'enumerate()' instead of 'range(len())'",
        ],
    )
    t.end()


@test('for-in/for-entries: transform: entries')
def _(t):
    t.transform('entries')
    t.end()


@test('for-in/for-entries: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/for-entries: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
