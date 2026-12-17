from tapify import test

from splin import babel, compare


def _call(source):
    found = []
    babel.traverse(babel.parse(source), {"Call": found.append})
    return found[0].node


@test("compare: get_template_values gives the variables of a template")
def _(t):
    result = sorted(compare.get_template_values(_call("f(1)\n"), "f(__a)"))
    expected = ["__a"]
    t.deep_equal(result, expected)
    t.end()


@test("compare: get_template_values gives None for another node")
def _(t):
    compare.get_template_values(_call("f(1)\n"), "g(__a)")
    t.not_ok(compare.get_template_values(_call("f(1)\n"), "g(__a)"))
    t.end()


@test("compare: root_name gives the node name of a template")
def _(t):
    result = compare.root_name("f(__a)")
    t.equal(result, "Call")
    t.end()


@test("compare: compare gives True when the template matches")
def _(t):
    t.ok(compare.compare(_call("f(1)\n"), "f(__a)"))
    t.end()


@test("compare: compare gives False for another node")
def _(t):
    t.not_ok(compare.compare(_call("f(1)\n"), "g(__a)"))
    t.end()
