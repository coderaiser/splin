from splin.plugins import splin as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@test("splin: transform: remove-comments")
def _(t):
    t.transform("remove_comments")
    t.end()
