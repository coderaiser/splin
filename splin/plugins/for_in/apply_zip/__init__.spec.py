from splin.plugins.for_in import apply_zip as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('for-in/apply-zip: report: apply_zip')
def _(t):
    t.report('apply_zip', ["Use 'zip()' instead of the index", "Use 'zip()' instead of the index"])
    t.end()


@test('for-in/apply-zip: transform: apply_zip')
def _(t):
    t.transform('apply_zip')
    t.end()


@test('for-in/apply-zip: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('for-in/apply-zip: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
