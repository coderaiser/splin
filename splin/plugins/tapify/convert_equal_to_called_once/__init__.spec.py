from splin.plugins.tapify import convert_equal_to_called_once as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/convert-equal-to-called-once: report: convert_equal_to_called_once')
def _(t):
    t.report('convert_equal_to_called_once', "Use 't.called_once()' instead of 't.equal()'")
    t.end()


@test('tapify/convert-equal-to-called-once: transform: convert_equal_to_called_once')
def _(t):
    t.transform('convert_equal_to_called_once')
    t.end()


@test('tapify/convert-equal-to-called-once: no report: no_convert_equal_to_called_once')
def _(t):
    t.no_report('no_convert_equal_to_called_once')
    t.end()


@test('tapify/convert-equal-to-called-once: no transform: no_convert_equal_to_called_once')
def _(t):
    t.no_transform('no_convert_equal_to_called_once')
    t.end()
