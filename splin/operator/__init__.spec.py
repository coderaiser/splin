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
