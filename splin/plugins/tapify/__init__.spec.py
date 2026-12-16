from tapify import test

from splin.plugins import tapify as plugin


@test("tapify plugin: name")
def _(t):
    t.equal(plugin.name, "tapify")
    t.end()


@test("tapify plugin: rules")
def _(t):
    t.deep_equal(sorted(plugin.rules), ["switch-expected-with-result"])
    t.end()
