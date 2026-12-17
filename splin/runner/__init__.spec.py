from types import SimpleNamespace

from tapify import test

from splin import runner


def _rule(match=None, **extra):
    return SimpleNamespace(
        report=lambda: "use g",
        replace=lambda: {"f(__a)": "g(__a)"},
        **({"match": match} if match else {}),
    )


def _plugin(**kwargs):
    return SimpleNamespace(name="p", rules={"r": _rule(**kwargs)})


@test("runner: run in check mode returns the source")
def _(t):
    t.equal(runner.run("f(1)\n", [_plugin()], fix=False, fix_count=1)[0], "f(1)\n")
    t.end()


@test("runner: run in check mode returns a place")
def _(t):
    _, places = runner.run("x = 1\nf(1)\n", [_plugin()], fix=False, fix_count=1)
    expected = [runner.Place("p/r", "use g", runner.Position(2, 0))]
    t.deep_equal(
        places,
        expected,
    )
    t.end()


@test("runner: run in fix mode returns the fixed source")
def _(t):
    t.equal(runner.run("f(1)  # c\n", [_plugin()], fix=True, fix_count=1)[0], "g(1)  # c\n")
    t.end()


@test("runner: run in fix mode returns no place after the fix")
def _(t):
    expected = []
    t.deep_equal(runner.run("f(1)\n", [_plugin()], fix=True, fix_count=1)[1], expected)
    t.end()


@test("runner: run with a guard that says no does not report")
def _(t):
    plugin = _plugin(match=lambda: {"f(__a)": lambda variables, path: False})
    expected = []
    t.deep_equal(runner.run("f(1)\n", [plugin], fix=False, fix_count=1)[1], expected)
    t.end()


@test("runner: run with a guard that says yes reports")
def _(t):
    plugin = _plugin(match=lambda: {"f(__a)": lambda variables, path: True})
    result = len(runner.run("f(1)\n", [plugin], fix=False, fix_count=1)[1])
    t.equal(result, 1)
    t.end()


@test("runner: one pass fixes one level")
def _(t):
    t.equal(runner.run("f(f(1))\n", [_plugin()], fix=True, fix_count=1)[0], "g(f(1))\n")
    t.end()


@test("runner: more passes fix the next level")
def _(t):
    t.equal(runner.run("f(f(1))\n", [_plugin()], fix=True, fix_count=2)[0], "g(g(1))\n")
    t.end()


@test("runner: passes stop when nothing changes")
def _(t):
    t.equal(runner.run("x = 1\n", [_plugin()], fix=True, fix_count=9)[0], "x = 1\n")
    t.end()
