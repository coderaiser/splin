from splin.plugins import remove_useless_comments as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test('remove-useless-comments: report')
def _(t):
    t.report('remove_comments', 'Remove the comment')
    t.end()


@test('remove-useless-comments: transform')
def _(t):
    t.transform('remove_comments')
    t.end()


@test('remove-useless-comments: no report')
def _(t):
    t.no_report('no_remove_comments')
    t.end()


@test('remove-useless-comments: no transform')
def _(t):
    t.no_transform('no_remove_comments')
    t.end()
