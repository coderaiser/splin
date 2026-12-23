from splin.plugins.numpy import apply_builtin_types as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('numpy/apply-builtin-types: report: apply_builtin_types')
def _(t):
    t.report('apply_builtin_types', ['Use builtin types instead of removed NumPy aliases'] * 4)
    t.end()


@test('numpy/apply-builtin-types: transform: apply_builtin_types')
def _(t):
    t.transform('apply_builtin_types')
    t.end()


@test('numpy/apply-builtin-types: no report after transform: apply_builtin_types')
def _(t):
    t.no_report_after_transform('apply_builtin_types')
    t.end()


@test('numpy/apply-builtin-types: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('numpy/apply-builtin-types: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('numpy/apply-builtin-types: no report: relative star import')
def _(t):
    t.no_report_code('from .a import *\n')
    t.end()
