from splin.plugins.types import remove_useless_conversion as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/remove-useless-conversion: report: remove_useless_conversion')
def _(t):
    t.report(
        'remove_useless_conversion',
        [
            "Remove useless 'bool()'",
            "Remove useless 'str()'",
            "Remove useless 'int()'",
            "Remove useless 'list()'",
            "Remove useless 'bool()'",
        ],
    )
    t.end()


@test('types/remove-useless-conversion: transform: remove_useless_conversion')
def _(t):
    t.transform('remove_useless_conversion')
    t.end()


@test('types/remove-useless-conversion: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/remove-useless-conversion: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
