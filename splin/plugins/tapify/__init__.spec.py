from tapify import test

from splin.plugins import tapify as plugin


@test("tapify plugin: name")
def _(t):
    t.equal(plugin.name, "tapify")
    t.end()


@test("tapify plugin: rules")
def _(t):
    t.deep_equal(
        sorted(plugin.rules),
        [
            "add-t-end",
            "apply-assertions-order",
            "apply-dedent",
            "convert-deep-equal-to-equal",
            "convert-equal-to-deep-equal",
            "convert-equal-to-not-ok",
            "convert-equal-to-ok",
            "convert-no-error-to-not-ok",
            "convert-ok-to-not-ok",
            "extract-result-from-assertion",
            "remove-default-messages",
            "remove-only",
            "remove-skip",
            "remove-useless-condition",
            "remove-useless-prefix",
            "remove-useless-t-end",
            "switch-expected-with-result",
        ],
    )
    t.end()
