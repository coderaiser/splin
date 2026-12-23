from splin.plugins.transformers import remove_safe_serialization as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('transformers/remove-safe-serialization: report: remove_safe_serialization')
def _(t):
    t.report('remove_safe_serialization', "Remove useless 'safe_serialization'")
    t.end()


@test('transformers/remove-safe-serialization: transform: remove_safe_serialization')
def _(t):
    t.transform('remove_safe_serialization')
    t.end()


@test(
    'transformers/remove-safe-serialization: no report after transform: remove_safe_serialization'
)
def _(t):
    t.no_report_after_transform('remove_safe_serialization')
    t.end()


@test('transformers/remove-safe-serialization: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('transformers/remove-safe-serialization: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('transformers: remove-safe-serialization: no transform: routes')
def _(t):
    t.no_transform('routes')
    t.end()
