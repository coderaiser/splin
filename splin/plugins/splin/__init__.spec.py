from tapify import test as tapify_test

from splin.plugins import splin as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


@tapify_test("splin plugin: name")
def _(t):
    t.equal(plugin.name, "splin")
    t.end()


@tapify_test("splin plugin: rules")
def _(t):
    t.deep_equal(sorted(plugin.rules), ["remove-comments"])
    t.end()


@test("splin: transform: remove-comments")
def _(t):
    t.transform("remove_comments")
    t.end()
