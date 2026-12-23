from splin.plugins.splin import includer as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/includer: report: includer')
def _(t):
    t.report('includer', 'Includer functions should return array')
    t.end()


@test('splin/includer: transform: includer')
def _(t):
    t.transform('includer')
    t.end()


@test('splin/includer: report: string')
def _(t):
    t.report('string', 'Includer functions should return array')
    t.end()


@test('splin/includer: transform: string')
def _(t):
    t.transform('string')
    t.end()


@test('splin/includer: report: return_string')
def _(t):
    t.report('return_string', 'Includer functions should return array')
    t.end()


@test('splin/includer: transform: return_string')
def _(t):
    t.transform('return_string')
    t.end()


@test('splin/includer: no report: no_includer')
def _(t):
    t.no_report('no_includer')
    t.end()


@test('splin/includer: no transform: no_includer')
def _(t):
    t.no_transform('no_includer')
    t.end()


@test('splin: includer: no transform: branch_routes')
def _(t):
    t.no_transform('branch_routes')
    t.end()


@test('splin: includer: no transform: nested_routes')
def _(t):
    t.no_transform('nested_routes')
    t.end()


@test('splin: includer: no transform: inner_routes')
def _(t):
    t.no_transform('inner_routes')
    t.end()
