from splin.plugins.functions import apply_cache as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('functions/apply-cache: transform: apply_cache')
def _(t):
    t.transform('apply_cache')
    t.end()


@test('functions/apply-cache: report: apply_cache')
def _(t):
    t.report('apply_cache', "Use 'cache' instead of 'lru_cache(maxsize=None)'")
    t.end()


@test('functions/apply-cache: no report after transform: apply_cache')
def _(t):
    t.no_report_after_transform('apply_cache')
    t.end()


@test('functions/apply-cache: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('functions/apply-cache: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()


@test('functions: apply-cache: no transform: checker_routes')
def _(t):
    t.no_transform('checker_routes')
    t.end()
