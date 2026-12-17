from splin.plugins.splin import remove_comments as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/remove-comments: report')
def _(t):
    t.report('remove_comments', 'Remove the comment')
    t.end()


@test('splin/remove-comments: transform')
def _(t):
    t.transform('remove_comments')
    t.end()


@test('splin/remove-comments: no report')
def _(t):
    t.no_report('no_remove_comments')
    t.end()


@test('splin/remove-comments: no transform')
def _(t):
    t.no_transform('no_remove_comments')
    t.end()
