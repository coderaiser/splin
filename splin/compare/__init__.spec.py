from tapify import test

from splin import babel, compare


def _call(source):
    found = []
    babel.traverse(babel.parse(source), {"Call": found.append})
    return found[0].node


@test("compare: match gives the variables of a template")
def _(t):
    t.deep_equal(sorted(compare.match("f(__a)", _call("f(1)\n"))), ["a"])
    t.end()


@test("compare: match gives None for another node")
def _(t):
    t.equal(compare.match("g(__a)", _call("f(1)\n")), None)
    t.end()


@test("compare: root_name gives the node name of a template")
def _(t):
    t.equal(compare.root_name("f(__a)"), "Call")
    t.end()


@test("compare: compare gives True when the template matches")
def _(t):
    t.ok(compare.compare(_call("f(1)\n"), "f(__a)"))
    t.end()


@test("compare: compare gives False for another node")
def _(t):
    t.not_ok(compare.compare(_call("f(1)\n"), "g(__a)"))
    t.end()
