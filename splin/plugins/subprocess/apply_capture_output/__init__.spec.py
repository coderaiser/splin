from splin.plugins.subprocess import apply_capture_output as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('subprocess/apply-capture-output: transform: apply_capture_output')
def _(t):
    t.transform('apply_capture_output')
    t.end()


@test('subprocess/apply-capture-output: report: apply_capture_output')
def _(t):
    t.report('apply_capture_output', "Use 'capture_output=True' for both pipes")
    t.end()


@test('subprocess/apply-capture-output: no report after transform: apply_capture_output')
def _(t):
    t.no_report_after_transform('apply_capture_output')
    t.end()


@test('subprocess/apply-capture-output: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('subprocess/apply-capture-output: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
