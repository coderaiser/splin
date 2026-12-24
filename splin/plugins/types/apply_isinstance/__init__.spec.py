from splin.plugins.types import apply_isinstance as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('types/apply-isinstance: report: apply_isinstance')
def _(t):
    t.report(
        'apply_isinstance',
        [
            "Use 'isinstance()' instead of 'type()'",
            "Use 'isinstance()' instead of 'type()'",
            "Use 'isinstance()' instead of 'type()'",
            "Use 'isinstance()' instead of 'type()'",
        ],
    )
    t.end()


@test('types/apply-isinstance: transform: apply_isinstance')
def _(t):
    t.transform('apply_isinstance')
    t.end()


@test('types/apply-isinstance: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('types/apply-isinstance: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
