from types import SimpleNamespace

from tapify import test

from splin import loader


def _rule(**extra):
    return SimpleNamespace(report=lambda: "m", replace=dict, **extra)


@test("loader: load names a rule with the name of its plugin")
def _(t):
    plugin = SimpleNamespace(name="p", rules={"r": _rule()})
    t.equal(loader.load([plugin])[0].name, "p/r")
    t.end()


@test("loader: load gives a rule with no guards a default")
def _(t):
    plugin = SimpleNamespace(name="p", rules={"r": _rule()})
    t.deep_equal(loader.load([plugin])[0].match(), {})
    t.end()


@test("loader: load keeps the guards of a rule")
def _(t):
    plugin = SimpleNamespace(name="p", rules={"r": _rule(match=lambda: {"a": 1})})
    t.deep_equal(loader.load([plugin])[0].match(), {"a": 1})
    t.end()


@test("loader: load gives all rules of all plugins")
def _(t):
    plugins = [
        SimpleNamespace(name="p", rules={"r": _rule(), "s": _rule()}),
        SimpleNamespace(name="q", rules={"r": _rule()}),
    ]
    t.deep_equal([rule.name for rule in loader.load(plugins)], ["p/r", "p/s", "q/r"])
    t.end()
