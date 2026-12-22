from splin.plugins.returns import apply_any as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Use '{}' instead of 'for'"


@test('returns/apply-any: report: loop')
def _(t):
    t.report(
        'loop',
        [
            MESSAGE.format('any'),
            MESSAGE.format('all'),
        ],
    )
    t.end()


@test('returns/apply-any: transform: loop')
def _(t):
    t.transform('loop')
    t.end()


@test('returns/apply-any: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('returns/apply-any: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
