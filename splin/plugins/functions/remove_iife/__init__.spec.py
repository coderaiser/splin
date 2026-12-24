from splin.plugins.functions import remove_iife as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('functions/remove-iife: report: remove_iife')
def _(t):
    t.report(
        'remove_iife',
        [
            'Remove an immediately called lambda',
            'Remove an immediately called lambda',
            'Remove an immediately called lambda',
        ],
    )
    t.end()


@test('functions/remove-iife: transform: remove_iife')
def _(t):
    t.transform('remove_iife')
    t.end()


@test('functions/remove-iife: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('functions/remove-iife: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
