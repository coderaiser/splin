from splin.plugins import remove_useless_comments as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('remove-useless-comments: report: remove_comments')
def _(t):
    t.report('remove_comments', 'Remove the comment')
    t.end()


@test('remove-useless-comments: transform: remove_comments')
def _(t):
    t.transform('remove_comments')
    t.end()


@test('remove-useless-comments: no report: no_remove_comments')
def _(t):
    t.no_report('no_remove_comments')
    t.end()


@test('remove-useless-comments: no transform: no_remove_comments')
def _(t):
    t.no_transform('no_remove_comments')
    t.end()


@test('remove-useless-comments: keep technical comments: no report: technical')
def _(t):
    t.no_report('technical')
    t.end()


@test('remove-useless-comments: keep technical comments: no transform: technical')
def _(t):
    t.no_transform('technical')
    t.end()


@test('remove-useless-comments: mixed')
def _(t):
    t.transform('mixed')
    t.end()


@test('remove-useless-comments: report: mixed')
def _(t):
    t.report('mixed', ['Remove the comment', 'Remove the comment', 'Remove the comment'])
    t.end()


@test('remove-useless-comments: transform: structure')
def _(t):
    t.transform('structure')
    t.end()
