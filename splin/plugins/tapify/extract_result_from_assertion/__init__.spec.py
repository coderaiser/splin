from splin.plugins.tapify import extract_result_from_assertion as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('tapify/extract-result-from-assertion: report: extract_result_from_assertion')
def _(t):
    t.report('extract_result_from_assertion', 'Extract result from assertion')
    t.end()


@test('tapify/extract-result-from-assertion: transform: extract_result_from_assertion')
def _(t):
    t.transform('extract_result_from_assertion')
    t.end()


@test('tapify/extract-result-from-assertion: no report: no_extract_result_from_assertion')
def _(t):
    t.no_report('no_extract_result_from_assertion')
    t.end()


@test('tapify/extract-result-from-assertion: no transform: no_extract_result_from_assertion')
def _(t):
    t.no_transform('no_extract_result_from_assertion')
    t.end()


@test('tapify/extract-result-from-assertion: no report: result')
def _(t):
    t.no_report('result')
    t.end()


@test('tapify/extract-result-from-assertion: no transform: result')
def _(t):
    t.no_transform('result')
    t.end()


@test('tapify/extract-result-from-assertion: no report: expected')
def _(t):
    t.no_report('expected')
    t.end()


@test('tapify/extract-result-from-assertion: no transform: expected')
def _(t):
    t.no_transform('expected')
    t.end()


@test('tapify/extract-result-from-assertion: no report: not_ok_sentinel')
def _(t):
    t.no_report('not_ok_sentinel')
    t.end()


@test('tapify/extract-result-from-assertion: no transform: not_ok_sentinel')
def _(t):
    t.no_transform('not_ok_sentinel')
    t.end()


@test('tapify/extract-result-from-assertion: transform: chain')
def _(t):
    t.transform('chain')
    t.end()


@test('tapify/extract-result-from-assertion: transform: attribute')
def _(t):
    t.transform('attribute')
    t.end()


@test('tapify: extract-result-from-assertion: report: routes')
def _(t):
    t.report('routes', ['Extract result from assertion'])
    t.end()


@test('tapify: extract-result-from-assertion: transform: routes')
def _(t):
    t.transform('routes')
    t.end()
