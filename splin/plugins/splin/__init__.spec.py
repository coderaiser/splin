from tapify import test

from splin.plugins import splin as plugin


@test("splin plugin: name")
def _(t):
    t.equal(plugin.name, "splin")
    t.end()


@test("splin plugin: rules")
def _(t):
    t.deep_equal(sorted(plugin.rules), ["remove-comments"])
    t.end()
