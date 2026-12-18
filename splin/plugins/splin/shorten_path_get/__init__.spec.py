from splin.plugins.splin import shorten_path_get as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/shorten-path-get: report: shorten_path_get')
def _(t):
    t.report('shorten_path_get', "Shorten 'path.get()'")
    t.end()


@test('splin/shorten-path-get: transform: shorten_path_get')
def _(t):
    t.transform('shorten_path_get')
    t.end()


@test('splin/shorten-path-get: report: three')
def _(t):
    t.report('three', "Shorten 'path.get()'")
    t.end()


@test('splin/shorten-path-get: transform: three')
def _(t):
    t.transform('three')
    t.end()


@test('splin/shorten-path-get: no report: no_shorten_path_get')
def _(t):
    t.no_report('no_shorten_path_get')
    t.end()


@test('splin/shorten-path-get: no transform: no_shorten_path_get')
def _(t):
    t.no_transform('no_shorten_path_get')
    t.end()
