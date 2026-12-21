from splin.plugins.splin import remove_empty_object_from_transform as rule
from splin.test import create_test

test = create_test(__file__, rule)
MESSAGE = "Avoid useless empty dict passed to 't.transform()'"


@test('splin/remove-empty-object-from-transform: report: remove_empty_object_from_transform')
def _(t):
    t.report('remove_empty_object_from_transform', MESSAGE)
    t.end()


@test('splin/remove-empty-object-from-transform: transform: remove_empty_object_from_transform')
def _(t):
    t.transform('remove_empty_object_from_transform')
    t.end()


@test('splin/remove-empty-object-from-transform: no report: with_options')
def _(t):
    t.no_report('with_options')
    t.end()


@test('splin/remove-empty-object-from-transform: no transform: with_options')
def _(t):
    t.no_transform('with_options')
    t.end()


@test('splin/remove-empty-object-from-transform: no report: without_options')
def _(t):
    t.no_report('without_options')
    t.end()


@test('splin/remove-empty-object-from-transform: no transform: without_options')
def _(t):
    t.no_transform('without_options')
    t.end()
