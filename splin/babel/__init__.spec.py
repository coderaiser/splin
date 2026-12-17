from tapify import test

from splin import babel

SOURCE = "x = f(a, b)  # c\ny = t.equal(expected, a)\n"


def _calls(source):
    root = babel.parse(source)
    found = []
    babel.traverse(root, {"Call": found.append})
    return root, found


@test("babel: generate returns the source of a parsed tree")
def _(t):
    result = babel.generate(babel.parse(SOURCE))
    t.equal(result, SOURCE)
    t.end()


@test("babel: traverse calls the visitor of each node with that name")
def _(t):
    result = len(_calls(SOURCE)[1])
    t.equal(result, 2)
    t.end()


@test("babel: traverse skips a node with no visitor")
def _(t):
    result = len(_calls("x = 1\n")[1])
    t.equal(result, 0)
    t.end()


@test("babel: path position has a line")
def _(t):
    t.equal(_calls(SOURCE)[1][1].position["line"], 2)
    t.end()


@test("babel: path position has a column")
def _(t):
    t.equal(_calls(SOURCE)[1][1].position["column"], 4)
    t.end()


@test("babel: a write to a node changes the generated code")
def _(t):
    root, calls = _calls(SOURCE)
    calls[0].node.func.value = "g"
    result = babel.generate(root)
    t.equal(result, "x = g(a, b)  # c\ny = t.equal(expected, a)\n")
    t.end()


@test("babel: a node reads its own pending change")
def _(t):
    _, calls = _calls(SOURCE)
    calls[0].node.func.value = "g"
    t.equal(calls[0].node.func.value, "g")
    t.end()


@test("babel: a node reads the value of the source")
def _(t):
    _, calls = _calls(SOURCE)
    t.equal(calls[0].node.func.value, "f")
    t.end()


@test("babel: a list field reads as a list of nodes")
def _(t):
    _, calls = _calls(SOURCE)
    t.equal(calls[0].node.args[1].value.value, "b")
    t.end()


@test("babel: a replace changes the generated code")
def _(t):
    root, calls = _calls(SOURCE)
    calls[0].replace_with(babel.template("g(__a)", {"__a": calls[1].node.args[1]}))
    result = babel.generate(root)
    t.equal(result, "x = g(a)  # c\ny = t.equal(expected, a)\n")
    t.end()


@test("babel: a second replace of one node does not win")
def _(t):
    _, calls = _calls(SOURCE)
    calls[0].replace_with(babel.template("g()"))
    t.not_ok(calls[0].replace_with(babel.template("h()")))
    t.end()


@test("babel: a replace of a node with a field write does not win")
def _(t):
    _, calls = _calls(SOURCE)
    calls[0].node.func = babel.template("h")
    t.not_ok(calls[0].replace_with(babel.template("g()")))
    t.end()


@test("babel: a field write after a replace is ignored")
def _(t):
    root, calls = _calls(SOURCE)
    calls[0].replace_with(babel.template("g()"))
    calls[0].node.func = babel.template("h")
    result = babel.generate(root)
    t.equal(result, "x = g()  # c\ny = t.equal(expected, a)\n")
    t.end()


@test("babel: is_name compares the fields")
def _(t):
    _, calls = _calls(SOURCE)
    t.ok(babel.is_name(calls[0].node.func, value="f"))
    t.end()


@test("babel: is_name fails for another value")
def _(t):
    _, calls = _calls(SOURCE)
    t.not_ok(babel.is_name(calls[0].node.func, value="g"))
    t.end()


@test("babel: is_call accepts a node")
def _(t):
    _, calls = _calls(SOURCE)
    t.ok(babel.is_call(calls[0].node))
    t.end()


@test("babel: get_template_values gives the variables of a template")
def _(t):
    _, calls = _calls(SOURCE)
    result = sorted(babel.get_template_values(calls[1].node, "t.equal(expected, __a)"))
    expected = ["__a"]
    t.deep_equal(result, expected)
    t.end()


@test("babel: get_template_values gives None when the node differs")
def _(t):
    _, calls = _calls(SOURCE)
    babel.get_template_values(calls[0].node, "t.equal(expected, __a)")
    t.not_ok(babel.get_template_values(calls[0].node, "t.equal(expected, __a)"))
    t.end()


@test("babel: get_template_values uses a placeholder inside an expression")
def _(t):
    _, calls = _calls("f(a.b)\n")
    result = sorted(babel.get_template_values(calls[0].node, "f(__a.b)"))
    expected = ["__a"]
    t.deep_equal(result, expected)
    t.end()


@test("babel: get_template_values keeps the keyword of an argument")
def _(t):
    _, calls = _calls("f(x=a)\n")
    result = sorted(babel.get_template_values(calls[0].node, "f(x=__a)"))
    expected = ["__a"]
    t.deep_equal(result, expected)
    t.end()


@test("babel: get_template_values ignores the spaces of the source")
def _(t):
    _, calls = _calls("f( a,b )\n")
    t.ok(babel.get_template_values(calls[0].node, "f(a, b)") is not None)
    t.end()


@test("babel: root_name gives the node name of a template")
def _(t):
    result = babel.root_name("t.equal(expected, __a)")
    t.equal(result, "Call")
    t.end()


@test("babel: template puts the source of a variable in the text")
def _(t):
    root, calls = _calls("t.equal(expected, a, 'm')\n")
    variables = babel.get_template_values(calls[0].node, "t.equal(expected, __a, __b)")
    calls[0].replace_with(babel.template("t.equal(__a, expected, __b)", variables))
    result = babel.generate(root)
    t.equal(result, "t.equal(a, expected, 'm')\n")
    t.end()


@test("babel: template puts the source of an expression variable in the text")
def _(t):
    root, calls = _calls("f(x.b)\n")
    variables = babel.get_template_values(calls[0].node, "f(__a.b)")
    calls[0].replace_with(babel.template("g(__a)", variables))
    result = babel.generate(root)
    t.equal(result, "g(x)\n")
    t.end()


@test("babel: get_template_values gives drafts")
def _(t):
    _, calls = _calls("f(1)\n")
    t.equal(babel.get_template_values(calls[0].node, "f(__a)")["__a"].value.value, "1")
    t.end()


@test("babel: predicates check the kind of a node")
def _(t):
    _, calls = _calls("f([1], {}, (1,), 'a', 1.5, 2)\n")
    kinds = [
        check(arg.value)
        for check, arg in zip(
            [
                babel.is_list,
                babel.is_dict,
                babel.is_tuple,
                babel.is_simple_string,
                babel.is_float,
                babel.is_integer,
            ],
            calls[0].node.args,
            strict=True,
        )
    ]
    t.deep_equal(kinds, [True] * 6)
    t.end()


@test("babel: path get reads a dotted name")
def _(t):
    _, calls = _calls("f(a, b)\n")
    t.equal(calls[0].get("args.1.value").node.value, "b")
    t.end()


@test("babel: path get keeps the parent")
def _(t):
    _, calls = _calls("f(a, b)\n")
    t.ok(calls[0].get("args.1").parent is calls[0])
    t.end()


@test("babel: two drafts of one node are equal")
def _(t):
    _, calls = _calls("f(a)\n")
    t.ok(calls[0].node.args[0] == calls[0].node.args[0])
    t.end()


@test("babel: a draft is not equal to a plain value")
def _(t):
    _, calls = _calls("f(a)\n")
    t.not_ok(calls[0].node == 1)
    t.end()


@test("babel: template builds a statement")
def _(t):
    root = babel.parse("import x\n")
    found = []
    babel.traverse(root, {"SimpleStatementLine": found.append})
    found[0].replace_with(babel.template("import y"))
    result = babel.generate(root)
    t.equal(result, "import y\n")
    t.end()


@test("babel: get_template_values uses __args for any arguments")
def _(t):
    _, calls = _calls("t.equal(1, 2, 3)\n")
    result = babel.get_template_values(calls[0].node, "t.__a(__args)").keys()
    t.deep_equal(result, {"__a": 1}.keys())
    t.end()


@test("babel: two drafts of one node have one hash")
def _(t):
    _, calls = _calls("f(a)\n")
    result = hash(calls[0].node.args[0])
    t.equal(result, hash(calls[0].node.args[0]))
    t.end()


@test("babel: template with statement builds a statement")
def _(t):
    root = babel.parse("x = 1\n")
    found = []
    babel.traverse(root, {"SimpleStatementLine": found.append})
    found[0].replace_with(babel.template("t.end()", statement=True))
    result = babel.generate(root)
    t.equal(result, "t.end()\n")
    t.end()


@test("babel: a nested change survives a moved node")
def _(t):
    root, calls = _calls("f(a)\ng(b)\n")
    block = root.body
    calls[0].node.args[0].value.value = "z"
    root.body = [block[1], block[0]]
    result = babel.generate(root)
    t.equal(result, "g(b)\nf(z)\n")
    t.end()


@test("babel: a path knows its parent")
def _(t):
    root = babel.parse("f(a)\n")
    found = []
    babel.traverse(root, {"Name": found.append})
    t.equal(found[0].parent.node.func.value, "f")
    t.end()


@test("babel: remove deletes a node from its list")
def _(t):
    root = babel.parse("x = 1\ny = 2\n")
    found = []
    babel.traverse(root, {"SimpleStatementLine": found.append})
    found[0].remove()
    result = babel.generate(root)
    t.equal(result, "y = 2\n")
    t.end()


@test("babel: a second remove of one node does not win")
def _(t):
    root = babel.parse("x = 1\n")
    found = []
    babel.traverse(root, {"SimpleStatementLine": found.append})
    found[0].remove()
    t.not_ok(found[0].remove())
    t.end()


@test("babel: simple_whitespace builds a node for a field")
def _(t):
    root = babel.parse("x = 1  # c\n")
    found = []
    babel.traverse(root, {"TrailingWhitespace": found.append})
    found[0].node.comment = None
    found[0].node.whitespace = babel.simple_whitespace()
    result = babel.generate(root)
    t.equal(result, "x = 1\n")
    t.end()
