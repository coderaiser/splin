from splin.plugins.classes import apply_str_enum as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('classes/apply-str-enum: report: apply_str_enum')
def _(t):
    t.report(
        'apply_str_enum',
        [
            "Use 'StrEnum' instead of 'str, Enum'",
            "Use 'StrEnum' instead of 'str, Enum'",
        ],
    )
    t.end()


@test('classes/apply-str-enum: transform: apply_str_enum')
def _(t):
    t.transform('apply_str_enum')
    t.end()


@test('classes/apply-str-enum: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('classes/apply-str-enum: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
