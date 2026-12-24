from splin.plugins.classes import remove_unused_private_method as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/remove-unused-private-method: report: remove_unused_private_method')
def _(t):
    t.report(
        'remove_unused_private_method',
        [
            "Private method '__unused' is never used",
        ],
    )
    t.end()


@test('classes/remove-unused-private-method: transform: remove_unused_private_method')
def _(t):
    t.transform('remove_unused_private_method')
    t.end()


@test('classes/remove-unused-private-method: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/remove-unused-private-method: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
