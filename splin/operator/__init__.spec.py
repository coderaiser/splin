from tapify import test

from splin import babel, operator


@test("operator: replace_with changes the code")
def _(t):
    root = babel.parse("f(a)\n")
    found = []
    babel.traverse(root, {"Call": found.append})
    operator.replace_with(found[0], babel.template("g(a)"))
    t.equal(babel.generate(root), "g(a)\n")
    t.end()


@test("operator: extract gives the variables of a template")
def _(t):
    found = []
    babel.traverse(babel.parse("f(a)\n"), {"Call": found.append})
    t.deep_equal(list(operator.extract(found[0], "f(__a)") or {}), ["a"])
    t.end()


@test("operator: remove deletes the node")
def _(t):
    root = babel.parse("x = 1\ny = 2\n")
    found = []
    babel.traverse(root, {"SimpleStatementLine": found.append})
    operator.remove(found[0])
    t.equal(babel.generate(root), "y = 2\n")
    t.end()
