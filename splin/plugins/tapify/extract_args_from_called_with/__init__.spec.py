from splin.plugins.tapify import extract_args_from_called_with as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/extract-args-from-called-with: report: nested')
def _(t):
    t.report('nested', "Extract 'args' from 't.called_with()'")
    t.end()


@test('tapify/extract-args-from-called-with: transform: nested')
def _(t):
    t.transform('nested')
    t.end()


@test('tapify/extract-args-from-called-with: no report: flat')
def _(t):
    t.no_report('flat')
    t.end()


@test('tapify/extract-args-from-called-with: no report: taken')
def _(t):
    t.no_report('taken')
    t.end()
