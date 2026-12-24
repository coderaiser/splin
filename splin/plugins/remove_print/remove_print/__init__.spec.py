from splin.plugins.remove_print import remove_print as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('remove-print/remove-print: report: remove_print')
def _(t):
    t.report(
        'remove_print',
        [
            "Unexpected 'print()'",
        ],
    )
    t.end()


@test('remove-print/remove-print: transform: remove_print')
def _(t):
    t.transform('remove_print')
    t.end()


@test('remove-print/remove-print: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('remove-print/remove-print: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
