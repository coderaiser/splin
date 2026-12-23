from splin.plugins.pandas import apply_offset_aliases as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('pandas/apply-offset-aliases: report: apply_offset_aliases')
def _(t):
    t.report('apply_offset_aliases', ["Use 'ME', 'QE' and 'YE' offset aliases"] * 4)
    t.end()


@test('pandas/apply-offset-aliases: transform: apply_offset_aliases')
def _(t):
    t.transform('apply_offset_aliases')
    t.end()


@test('pandas/apply-offset-aliases: no report after transform: apply_offset_aliases')
def _(t):
    t.no_report_after_transform('apply_offset_aliases')
    t.end()


@test('pandas/apply-offset-aliases: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('pandas/apply-offset-aliases: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
